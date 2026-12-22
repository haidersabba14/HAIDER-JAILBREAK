#pragma once

#include <string>
#include <string_view>

namespace haider::core {

struct DiagnosticReport {
    std::string model;
    std::string firmware;
    bool model_known{false};
    bool firmware_known{false};
};

// Parses a user-supplied, plain-text diagnostic export.
// Accepted keys: model and firmware. Unknown keys and duplicate keys fail.
// This function never reads from or communicates with a console.
bool parse_diagnostic_report(std::string_view input,
                             DiagnosticReport& output,
                             std::string& error);

} // namespace haider::core
