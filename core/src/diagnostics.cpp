#include "haider/core/diagnostics.hpp"
#include "haider/core/version.hpp"

#include <algorithm>
#include <cctype>

namespace haider::core {
namespace {

std::string_view trim(std::string_view value) {
    while (!value.empty() && std::isspace(static_cast<unsigned char>(value.front())))
        value.remove_prefix(1);
    while (!value.empty() && std::isspace(static_cast<unsigned char>(value.back())))
        value.remove_suffix(1);
    return value;
}

bool supported_model(std::string_view model) {
    return model == "PS4 Fat" || model == "PS4 Slim" || model == "PS4 Pro";
}

} // namespace

bool parse_diagnostic_report(std::string_view input,
                             DiagnosticReport& output,
                             std::string& error) {
    output = DiagnosticReport{};
    error.clear();

    if (input.empty() || input.size() > 4096) {
        error = "Report must contain between 1 and 4096 bytes.";
        return false;
    }

    bool seen_model = false;
    bool seen_firmware = false;
    std::size_t line_number = 0;

    while (!input.empty()) {
        ++line_number;
        const auto newline = input.find('\n');
        auto line = input.substr(0, newline);
        input = newline == std::string_view::npos
            ? std::string_view{}
            : input.substr(newline + 1);

        if (!line.empty() && line.back() == '\r') line.remove_suffix(1);
        line = trim(line);
        if (line.empty() || line.front() == '#') continue;

        const auto equals = line.find('=');
        if (equals == std::string_view::npos) {
            error = "Malformed line " + std::to_string(line_number) + ": expected key=value.";
            return false;
        }

        const auto key = trim(line.substr(0, equals));
        const auto value = trim(line.substr(equals + 1));
        if (value.empty()) {
            error = "Empty value on line " + std::to_string(line_number) + ".";
            return false;
        }

        if (key == "model") {
            if (seen_model) {
                error = "Duplicate model field.";
                return false;
            }
            if (!supported_model(value)) {
                error = "Unsupported model value.";
                return false;
            }
            output.model.assign(value);
            output.model_known = true;
            seen_model = true;
        } else if (key == "firmware") {
            if (seen_firmware) {
                error = "Duplicate firmware field.";
                return false;
            }
            if (!is_valid_version(value)) {
                error = "Invalid firmware version.";
                return false;
            }
            output.firmware.assign(value);
            output.firmware_known = true;
            seen_firmware = true;
        } else {
            error = "Unknown field on line " + std::to_string(line_number) + ".";
            return false;
        }
    }

    if (!seen_model && !seen_firmware) {
        error = "Report contains no recognized fields.";
        return false;
    }

    return true;
}

} // namespace haider::core
