#include "haider/core/version.hpp"

#include <cassert>

int main() {
    using haider::core::is_valid_version;

    assert(is_valid_version("11.00"));
    assert(is_valid_version("9.00"));
    assert(is_valid_version("1.2.3"));
    assert(!is_valid_version(""));
    assert(!is_valid_version(".11"));
    assert(!is_valid_version("11."));
    assert(!is_valid_version("11..0"));
    assert(!is_valid_version("11 beta"));
    assert(!is_valid_version("v11.00"));
    return 0;
}
