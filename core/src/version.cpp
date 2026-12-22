#include "haider/core/version.hpp"

#include <cctype>

namespace haider::core {

bool is_valid_version(std::string_view value) noexcept {
    if (value.empty() || value.size() > 32) return false;

    bool has_digit = false;
    bool previous_dot = true;

    for (unsigned char ch : value) {
        if (std::isdigit(ch)) {
            has_digit = true;
            previous_dot = false;
        } else if (ch == '.') {
            if (previous_dot) return false;
            previous_dot = true;
        } else {
            return false;
        }
    }

    return has_digit && !previous_dot;
}

} // namespace haider::core
