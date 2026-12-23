#include "haider/core/firmware.hpp"

#include <cassert>
#include <vector>

int main() {
    using namespace haider::core;

    const std::vector<FirmwareRecord> empty;
    assert(evaluate_firmware(ConsoleModel::Fat, "11.00", empty).status ==
           CompatibilityStatus::NotListed);
    assert(evaluate_firmware(ConsoleModel::Fat, "bad", empty).status ==
           CompatibilityStatus::InvalidInput);

    const std::vector<FirmwareRecord> unverified{
        {ConsoleModel::Fat, "11.00", EvidenceState::Researching, "", ""}
    };
    assert(evaluate_firmware(ConsoleModel::Fat, "11.00", unverified).status ==
           CompatibilityStatus::Unverified);
    assert(evaluate_firmware(ConsoleModel::Slim, "11.00", unverified).status ==
           CompatibilityStatus::NotListed);

    const std::vector<FirmwareRecord> confirmed{
        {ConsoleModel::Pro, "10.50", EvidenceState::Confirmed,
         "https://example.org/evidence", "2026-12-23"}
    };
    assert(evaluate_firmware(ConsoleModel::Pro, "10.50", confirmed).status ==
           CompatibilityStatus::Confirmed);

    const std::vector<FirmwareRecord> duplicate{
        {ConsoleModel::Fat, "9.00", EvidenceState::Confirmed,
         "https://example.org/a", "2026-12-23"},
        {ConsoleModel::Fat, "9.00", EvidenceState::Confirmed,
         "https://example.org/b", "2026-12-23"}
    };
    assert(evaluate_firmware(ConsoleModel::Fat, "9.00", duplicate).status ==
           CompatibilityStatus::Unverified);
    return 0;
}
