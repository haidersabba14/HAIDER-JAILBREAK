#pragma once

#include <string>
#include <string_view>
#include <vector>

namespace haider::core {

enum class ConsoleModel { Fat, Slim, Pro };
enum class EvidenceState { Unknown, Researching, Tested, Confirmed };
enum class CompatibilityStatus { InvalidInput, NotListed, Unverified, Confirmed };

struct FirmwareRecord {
    ConsoleModel model;
    std::string firmware;
    EvidenceState evidence{EvidenceState::Unknown};
    std::string source_url;
    std::string verified_on;
};

struct CompatibilityResult {
    CompatibilityStatus status{CompatibilityStatus::InvalidInput};
    std::string message;
};

// Pure lookup only. It never probes a console or infers compatibility from a
// firmware number. A Confirmed record is trusted only as a maintainer assertion
// backed by separately reviewed evidence and provenance.
CompatibilityResult evaluate_firmware(
    ConsoleModel model,
    std::string_view firmware,
    const std::vector<FirmwareRecord>& catalogue);

} // namespace haider::core
