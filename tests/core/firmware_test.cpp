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

    const std::vector<FirmwareRecord> researching{
        {ConsoleModel::Fat, "11.00", EvidenceState::Researching, "", ""}
    };
    assert(evaluate_firmware(ConsoleModel::Fat, "11.00", researching).status ==
           CompatibilityStatus::Unverified);
    assert(evaluate_firmware(ConsoleModel::Slim, "11.00", researching).status ==
           CompatibilityStatus::NotListed);

    const std::vector<FirmwareRecord> community{
        {ConsoleModel::Pro, "13.52", EvidenceState::CommunityReported,
         "https://example.org/research", ""}
    };
    assert(evaluate_firmware(ConsoleModel::Pro, "13.52", community).status ==
           CompatibilityStatus::CommunityResearchOnly);

    const std::vector<FirmwareRecord> bad_community{
        {ConsoleModel::Pro, "13.52", EvidenceState::CommunityReported,
         "http://example.org/research", ""}
    };
    assert(evaluate_firmware(ConsoleModel::Pro, "13.52", bad_community).status ==
           CompatibilityStatus::Unverified);

    const std::vector<FirmwareRecord> independent{
        {ConsoleModel::Pro, "10.50", EvidenceState::IndependentlyTested,
         "https://example.org/evidence", "2026-12-23", "test-001",
         "CUH-7216B", "passive status observation", "Status page rendered", "Reviewer"}
    };
    assert(evaluate_firmware(ConsoleModel::Pro, "10.50", independent).status ==
           CompatibilityStatus::IndependentlyTested);

    const std::vector<FirmwareRecord> incomplete{
        {ConsoleModel::Pro, "10.50", EvidenceState::IndependentlyTested,
         "https://example.org/evidence", "2026-12-23"}
    };
    assert(evaluate_firmware(ConsoleModel::Pro, "10.50", incomplete).status ==
           CompatibilityStatus::Unverified);

    const std::vector<FirmwareRecord> bad_date{
        {ConsoleModel::Pro, "10.50", EvidenceState::Reproduced,
         "https://example.org/evidence", "2026-02-30", "test-002",
         "CUH-7216B", "passive status observation", "Status page rendered", "Reviewer"}
    };
    assert(evaluate_firmware(ConsoleModel::Pro, "10.50", bad_date).status ==
           CompatibilityStatus::Unverified);

    const std::vector<FirmwareRecord> duplicate{
        {ConsoleModel::Fat, "9.00", EvidenceState::CommunityReported,
         "https://example.org/a", ""},
        {ConsoleModel::Fat, "9.00", EvidenceState::CommunityReported,
         "https://example.org/b", ""}
    };
    assert(evaluate_firmware(ConsoleModel::Fat, "9.00", duplicate).status ==
           CompatibilityStatus::Unverified);

    return 0;
}
