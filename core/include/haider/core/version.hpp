#pragma once

#include <string>
#include <string_view>

namespace haider::core {

// Parses a dotted numeric version such as "11.00" or "10.50".
// Returns false for empty, malformed, or excessively long input.
bool is_valid_version(std::string_view value) noexcept;

// A deliberately small, read-only identity record. Unknown values stay unknown.
struct DeviceInfo {
    std::string model;
    std::string firmware;
    bool model_known{false};
    bool firmware_known{false};
};

} // namespace haider::core
