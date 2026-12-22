#include "haider/core/diagnostics.hpp"

#include <cassert>
#include <string>

int main() {
    using haider::core::DiagnosticReport;
    using haider::core::parse_diagnostic_report;

    DiagnosticReport report;
    std::string error;

    assert(parse_diagnostic_report(
        "# HAIDER diagnostic export\r\nmodel=PS4 Fat\r\nfirmware=11.00\r\n",
        report, error));
    assert(report.model_known && report.model == "PS4 Fat");
    assert(report.firmware_known && report.firmware == "11.00");

    assert(parse_diagnostic_report("firmware=9.00\n", report, error));
    assert(!report.model_known && report.firmware_known);

    assert(!parse_diagnostic_report("", report, error));
    assert(!parse_diagnostic_report("model=Unknown\n", report, error));
    assert(!parse_diagnostic_report("firmware=11..0\n", report, error));
    assert(!parse_diagnostic_report("model=PS4 Fat\nmodel=PS4 Pro\n", report, error));
    assert(!parse_diagnostic_report("model=PS4 Fat\nextra=value\n", report, error));
    assert(!parse_diagnostic_report("model=\n", report, error));
    assert(!parse_diagnostic_report("not-a-field\n", report, error));
    assert(!parse_diagnostic_report(std::string(4097, 'x'), report, error));

    return 0;
}
