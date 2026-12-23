import SwiftUI

struct DashboardView: View {
    @State private var host = "192.168.1.100"
    @State private var bridgeText = "غير متاح"
    @State private var statusText = "غير متصل"
    @State private var firmware = "غير معروف"
    @State private var model = "غير معروف"
    @State private var bridgeVersion = "غير معروف"
    @State private var isBusy = false
    @State private var errorText: String?

    private let blue = Color(red: 0.10, green: 0.55, blue: 1.0)

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 18) {
                    header
                    connectionCard
                    statusCard
                    toolsGrid
                    Text("مهم: إصدار Bridge الحالي يستمع إلى localhost فقط، لذلك لا يمكن الوصول إليه من iPhone عبر Wi-Fi. اتصال الشبكة يحتاج إصداراً لاحقاً مع مصادقة ومراجعة أمنية.")
                        .font(.footnote)
                        .foregroundStyle(.orange)
                        .multilineTextAlignment(.center)
                        .padding(.horizontal)
                    Text("التطبيق لا يشغّل exploits ولا يعدّل نظام PS4.")
                        .font(.footnote)
                        .foregroundStyle(.secondary)
                        .multilineTextAlignment(.center)
                        .padding(.horizontal)
                }
                .padding()
            }
            .background(Color(red: 0.035, green: 0.045, blue: 0.065))
            .toolbar(.hidden, for: .navigationBar)
            .alert("تعذر الاتصال", isPresented: Binding(
                get: { errorText != nil },
                set: { if !$0 { errorText = nil } }
            )) {
                Button("حسناً", role: .cancel) { errorText = nil }
            } message: {
                Text(errorText ?? "")
            }
        }
        .tint(blue)
    }

    private var header: some View {
        VStack(alignment: .leading, spacing: 6) {
            HStack {
                Image(systemName: "shield.lefthalf.filled")
                    .font(.system(size: 27, weight: .bold))
                    .foregroundStyle(blue)
                Spacer()
                Text("iPHONE EDITION")
                    .font(.caption.weight(.bold))
                    .tracking(1.5)
                    .foregroundStyle(blue)
            }
            Text("HAIDER JAILBREAK")
                .font(.system(size: 27, weight: .black))
            Text("PS4 companion • Read-only status")
                .font(.subheadline)
                .foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.vertical, 8)
    }

    private var connectionCard: some View {
        VStack(alignment: .leading, spacing: 12) {
            Label("عنوان Bridge", systemImage: "wifi")
                .font(.headline)
            TextField("عنوان IP مثل 192.168.1.100", text: $host)
                .textInputAutocapitalization(.never)
                .keyboardType(.decimalPad)
                .padding(12)
                .background(.white.opacity(0.07), in: RoundedRectangle(cornerRadius: 12))
            Button(action: connect) {
                HStack {
                    if isBusy { ProgressView().tint(.white) }
                    Text(isBusy ? "جاري الفحص..." : "فحص Bridge")
                        .fontWeight(.bold)
                }
                .frame(maxWidth: .infinity)
                .padding(13)
                .background(blue, in: RoundedRectangle(cornerRadius: 12))
            }
            .disabled(isBusy || host.isEmpty)
        }
        .padding()
        .background(.white.opacity(0.055), in: RoundedRectangle(cornerRadius: 18))
    }

    private var statusCard: some View {
        VStack(alignment: .leading, spacing: 14) {
            Label("حالة الاتصال", systemImage: "gamecontroller")
                .font(.headline)
            statusRow("خدمة Bridge", bridgeText)
            statusRow("اتصال PS4", statusText)
            statusRow("إصدار Bridge", bridgeVersion)
            statusRow("الموديل", model)
            statusRow("Firmware", firmware)
        }
        .padding()
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(.white.opacity(0.055), in: RoundedRectangle(cornerRadius: 18))
    }

    private var toolsGrid: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("الأدوات")
                .font(.headline)
            LazyVGrid(columns: [GridItem(.flexible()), GridItem(.flexible())], spacing: 12) {
                toolTile("نقل الملفات", "doc.on.doc", "معطّل")
                toolTile("مدير الأدوات", "square.grid.2x2", "قريباً")
                toolTile("معلومات النظام", "info.circle", "قراءة فقط")
                toolTile("سجل الاتصال", "list.bullet.rectangle", "قريباً")
            }
        }
    }

    private func toolTile(_ title: String, _ symbol: String, _ subtitle: String) -> some View {
        VStack(alignment: .leading, spacing: 10) {
            Image(systemName: symbol).font(.title2).foregroundStyle(blue)
            Text(title).font(.subheadline.weight(.bold))
            Text(subtitle).font(.caption).foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, minHeight: 92, alignment: .leading)
        .padding()
        .background(.white.opacity(0.055), in: RoundedRectangle(cornerRadius: 16))
    }

    private func statusRow(_ title: String, _ value: String) -> some View {
        HStack {
            Text(title).foregroundStyle(.secondary)
            Spacer()
            Text(value).fontWeight(.medium).multilineTextAlignment(.trailing)
        }
        .font(.subheadline)
    }

    private func connect() {
        let cleanHost = host.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !cleanHost.isEmpty,
              !cleanHost.contains("/"),
              !cleanHost.contains(":"),
              let url = URL(string: "http://\(cleanHost):8787/api/v1/status"),
              url.host != nil else {
            errorText = "أدخل عنوان IPv4 أو اسم مضيف صالحاً بدون http أو منفذ."
            return
        }

        isBusy = true
        var request = URLRequest(url: url)
        request.timeoutInterval = 4
        request.cachePolicy = .reloadIgnoringLocalCacheData
        URLSession.shared.dataTask(with: request) { data, response, error in
            DispatchQueue.main.async {
                isBusy = false
                guard error == nil, let http = response as? HTTPURLResponse,
                      (200...299).contains(http.statusCode), let data,
                      let payload = try? JSONDecoder().decode(BridgeStatus.self, from: data),
                      payload.bridge == "HAIDER PS4 Bridge",
                      payload.state == "service_ready",
                      !payload.version.isEmpty else {
                    bridgeText = "غير متاح"
                    statusText = "غير متصل"
                    model = "غير معروف"
                    firmware = "غير معروف"
                    bridgeVersion = "غير معروف"
                    errorText = "لم يصل رد صالح من Bridge. ملاحظة: الإصدار الحالي يعمل على localhost فقط ولا يقبل اتصالات iPhone عبر الشبكة."
                    return
                }

                bridgeText = "متاح"
                bridgeVersion = payload.version
                if payload.connectionState == "connected", let device = payload.device {
                    statusText = "متصل"
                    model = device.model ?? "غير معروف"
                    firmware = device.firmware ?? "غير معروف"
                } else {
                    statusText = "Bridge متاح، PS4 غير متصل"
                    model = payload.device?.model ?? "غير معروف"
                    firmware = payload.device?.firmware ?? "غير معروف"
                }
            }
        }.resume()
    }
}

private struct BridgeStatus: Decodable {
    let bridge: String
    let version: String
    let state: String
    let connectionState: String
    let device: DeviceStatus?

    enum CodingKeys: String, CodingKey {
        case bridge
        case version
        case state
        case connectionState = "connection_state"
        case device
    }
}

private struct DeviceStatus: Decodable {
    let model: String?
    let firmware: String?
}
