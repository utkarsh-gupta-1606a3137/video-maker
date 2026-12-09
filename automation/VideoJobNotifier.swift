import AppKit
import OSLog
import UserNotifications

final class Notifier: NSObject, NSApplicationDelegate, UNUserNotificationCenterDelegate {
    let center = UNUserNotificationCenter.current()
    let log = Logger(subsystem: "com.utkarshgupta.video-jobs.notifications", category: "click")

    func applicationWillFinishLaunching(_ notification: Notification) {
        center.delegate = self
    }

    func applicationDidFinishLaunching(_ notification: Notification) {
        let args = CommandLine.arguments
        guard (4...5).contains(args.count), args[1] == "--post", let thread = UUID(uuidString: args[3]) else {
            // Notification Center can launch the app to deliver a click.
            DispatchQueue.main.asyncAfter(deadline: .now() + 5) { NSApp.terminate(nil) }
            return
        }

        if args.count == 5 {
            center.getNotificationSettings { settings in
                guard settings.authorizationStatus == .authorized else { self.fail("Notifications are disabled") }
                self.post(lesson: args[2], thread: thread, receipt: args[4])
            }
        } else {
            center.requestAuthorization(options: [.alert]) { allowed, error in
                guard allowed else { self.fail(error?.localizedDescription ?? "Notifications are disabled") }
                self.post(lesson: args[2], thread: thread, receipt: nil)
            }
        }
    }

    private func post(lesson: String, thread: UUID, receipt: String?) {
        let content = UNMutableNotificationContent()
        content.title = "Video ready: \(lesson)"
        content.body = "Click to open this video’s chat in Codex."
        content.userInfo = ["thread": thread.uuidString.lowercased()]
        let request = UNNotificationRequest(identifier: thread.uuidString, content: content, trigger: nil)
        center.add(request) { error in
            if let error { self.fail(error.localizedDescription) }
            if let receipt {
                do {
                    try Data().write(to: URL(fileURLWithPath: receipt))
                } catch {
                    self.fail(error.localizedDescription)
                }
            }
            DispatchQueue.main.async { NSApp.terminate(nil) }
        }
    }

    private func fail(_ message: String) -> Never {
        FileHandle.standardError.write(Data((message + "\n").utf8))
        exit(1)
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter,
                                willPresent notification: UNNotification,
                                withCompletionHandler completion: @escaping (UNNotificationPresentationOptions) -> Void) {
        completion([.banner, .list])
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter,
                                didReceive response: UNNotificationResponse,
                                withCompletionHandler completion: @escaping () -> Void) {
        DispatchQueue.main.async {
            if response.actionIdentifier == UNNotificationDefaultActionIdentifier,
               let value = response.notification.request.content.userInfo["thread"] as? String,
               let thread = UUID(uuidString: value),
               let url = URL(string: "codex://threads/\(thread.uuidString.lowercased())") {
                let opened = NSWorkspace.shared.open(url)
                self.log.notice("Codex chat \(thread.uuidString, privacy: .public) handed off: \(opened)")
            }
            completion()
            NSApp.terminate(nil)
        }
    }
}

let app = NSApplication.shared
let notifier = Notifier()
app.delegate = notifier
app.run()
