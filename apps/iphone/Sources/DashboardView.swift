import SwiftUI

struct DashboardView: View {
    @State private var host = "192.168.1.100"
    @State private var statusText = "غير متصل"
    @State private var firmware = "غير معروف"
    @State private var model = "غير معروف"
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
                    Text("يتطلب التطبيق خدمة Bridge محلية على PS4. لا يتم تشغيل exploits أو تعديل النظام من هذا التطبيق.")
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
            Text("PS4 companion • Local network")
                .font(.subheadline)
                .foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.vertical, 8)
    }

    private var connectionCard: some View {
        VStack(alignment: .leading, spacing: 12) {
            Label("اتصال PS4", systemImage: "wifi")
                .font(.headline)
            TextField("عنوان IP مثل 192.168.1.100", text: $host)
                .textInputAutocapitalization(.never)
                .keyboardType(.decimalPad)
                .padding(12)
                .background(.white.opacity(0.07), in: RoundedRectangle(cornerRadius: 12))
            Button(action: connect) {
                HStack {
                    if isBusy { ProgressView().tint(.white) }
                    Text(isBusy ? "جاري الفحص..." : "فحص الاتصال")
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
            Label("حالة الجهاز", systemImage: "gamecontroller")
                .font(.headline)
            statusRow("الاتصال", statusText)
            statusRow("الموديل", model)
            statusRow("Firmware", firmware)
            statusRow("حالة GoldHEN", "غير متاحة حتى يوفّر Bridge بيانات موثوقة")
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
                toolTile("نقل الملفات", "doc.on.doc", "يتطلب Bridge")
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
        guard let url = URL(string: "http://\(host):8787/api/v1/status") else {
            errorText = "عنوان IP غير صالح."
            return
        }
        isBusy = true
        var request = URLRequest(url: url)
        request.timeoutInterval = 4
        URLSession.shared.dataTask(with: request) { data, response, error in
            DispatchQueue.main.async {
                isBusy = false
                guard error == nil, let http = response as? HTTPURLResponse,
                      (200...299).contains(http.statusCode), let data,
                      let payload = try? JSONDecoder().decode(ConsoleStatus.self, from: data) else {
                    statusText = "فشل الاتصال"
                    errorText = "لم يتم العثور على PS4 Bridge على هذا العنوان. تأكد من تشغيل الخدمة على الشبكة نفسها."
                    return
                }
                statusText = "متصل"
                model = payload.model ?? "غير معروف"
                firmware = payload.firmware ?? "غير معروف"
            }
        }.resume()
    }
}

private struct ConsoleStatus: Decodable {
    let model: String?
    let firmware: String?
}
