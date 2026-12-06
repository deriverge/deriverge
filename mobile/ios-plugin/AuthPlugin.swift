import Foundation
import Capacitor
import AuthenticationServices
import CryptoKit
import UIKit

// Tapkasa: přihlášení k účtu deriverge (nepovinný účet se synchronizací).
//
// JS strana (mobile/bridge.js):
//   Capacitor.Plugins.TapkasaAuth.apple()          → { identityToken, nonce, name }
//   Capacitor.Plugins.TapkasaAuth.browser({ url }) → { url }
//
// apple(): nativní Sign in with Apple. Náhodný nonce vzniká tady, Apple
// dostane jeho SHA-256 (hex) a stránce se vrací původní hodnota; server
// (POST /v1/auth/apple) ověří, že token nese její otisk. Jméno dává Apple
// jen při prvním přihlášení.
// browser(): přihlášení v prohlížeči (Google, případně Apple přes web)
// v ASWebAuthenticationSession; server se vrací na com.deriverge.tapkasa://auth
// a adresa (s signin_code nebo signin_error) jde stránce, která kód vymění.
// Zrušení uživatelem vrací chybu s kódem "cancelled", jiná chyba "failed".

@objc(AuthPlugin)
public class AuthPlugin: CAPPlugin, CAPBridgedPlugin, ASAuthorizationControllerDelegate,
    ASAuthorizationControllerPresentationContextProviding, ASWebAuthenticationPresentationContextProviding {
    public let identifier = "AuthPlugin"
    public let jsName = "TapkasaAuth"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "apple", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "browser", returnType: CAPPluginReturnPromise)
    ]

    private static let callbackScheme = "com.deriverge.tapkasa"

    private var appleCall: CAPPluginCall?
    private var rawNonce = ""
    private var webSession: ASWebAuthenticationSession?

    // MARK: Sign in with Apple

    @objc func apple(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            if let previous = self.appleCall {
                previous.reject("cancelled", "cancelled")
            }
            self.appleCall = call
            self.rawNonce = AuthPlugin.randomNonce()
            let request = ASAuthorizationAppleIDProvider().createRequest()
            request.requestedScopes = [.fullName, .email]
            request.nonce = AuthPlugin.sha256Hex(self.rawNonce)
            let controller = ASAuthorizationController(authorizationRequests: [request])
            controller.delegate = self
            controller.presentationContextProvider = self
            controller.performRequests()
        }
    }

    public func authorizationController(controller: ASAuthorizationController,
                                        didCompleteWithAuthorization authorization: ASAuthorization) {
        guard let call = appleCall else { return }
        appleCall = nil
        guard let credential = authorization.credential as? ASAuthorizationAppleIDCredential,
              let data = credential.identityToken,
              let token = String(data: data, encoding: .utf8) else {
            call.reject("failed", "failed")
            return
        }
        var name = ""
        if let parts = credential.fullName {
            name = PersonNameComponentsFormatter().string(from: parts).trimmingCharacters(in: .whitespacesAndNewlines)
        }
        call.resolve(["identityToken": token, "nonce": rawNonce, "name": name])
    }

    public func authorizationController(controller: ASAuthorizationController, didCompleteWithError error: Error) {
        guard let call = appleCall else { return }
        appleCall = nil
        let cancelled = (error as? ASAuthorizationError)?.code == .canceled
        call.reject(cancelled ? "cancelled" : "failed", cancelled ? "cancelled" : "failed", error)
    }

    public func presentationAnchor(for controller: ASAuthorizationController) -> ASPresentationAnchor {
        return anchor()
    }

    // MARK: Přihlášení v prohlížeči

    @objc func browser(_ call: CAPPluginCall) {
        guard let text = call.getString("url"), let url = URL(string: text),
              url.scheme == "https" || url.scheme == "http" else {
            call.reject("failed", "failed")
            return
        }
        DispatchQueue.main.async {
            let session = ASWebAuthenticationSession(url: url, callbackURLScheme: AuthPlugin.callbackScheme) { [weak self] back, error in
                DispatchQueue.main.async {
                    self?.webSession = nil
                    if let back = back {
                        call.resolve(["url": back.absoluteString])
                        return
                    }
                    let cancelled = (error as? ASWebAuthenticationSessionError)?.code == .canceledLogin
                    call.reject(cancelled ? "cancelled" : "failed", cancelled ? "cancelled" : "failed", error)
                }
            }
            session.presentationContextProvider = self
            // sdílené cookies prohlížeče: kdo je v Safari přihlášený u Googlu, nemusí znovu
            session.prefersEphemeralWebBrowserSession = false
            self.webSession = session
            if !session.start() {
                self.webSession = nil
                call.reject("failed", "failed")
            }
        }
    }

    public func presentationAnchor(for session: ASWebAuthenticationSession) -> ASPresentationAnchor {
        return anchor()
    }

    // MARK: Pomocné

    private func anchor() -> ASPresentationAnchor {
        if let window = bridge?.viewController?.view.window {
            return window
        }
        let scenes = UIApplication.shared.connectedScenes.compactMap { $0 as? UIWindowScene }
        if let window = scenes.flatMap({ $0.windows }).first(where: { $0.isKeyWindow }) ?? scenes.first?.windows.first {
            return window
        }
        return ASPresentationAnchor()
    }

    private static func randomNonce() -> String {
        var bytes = [UInt8](repeating: 0, count: 32)
        if SecRandomCopyBytes(kSecRandomDefault, bytes.count, &bytes) != errSecSuccess {
            return UUID().uuidString + UUID().uuidString
        }
        return bytes.map { String(format: "%02x", $0) }.joined()
    }

    private static func sha256Hex(_ text: String) -> String {
        return SHA256.hash(data: Data(text.utf8)).map { String(format: "%02x", $0) }.joined()
    }
}
