#pragma once

#include <string>
#include <string_view>
#include <vector>

namespace haider::core {

enum class ConsoleModel { Fat, Slim, Pro };
enum class EvidenceState { Unknown, Researching, CommunityReported, IndependentlyTested, Reproduced };
enum class CompatibilityStatus {
    InvalidInput, NotListed, Unverified, CommunityResearchOnly,
    IndependentlyTested, Reproduced
};

struct FirmwareRecord {
    ConsoleModel model;
    std::string firmware;
    EvidenceState evidence{EvidenceState::Unknown};
    std::string source_url;
    std::string verified_on;
    std::string test_id;
    std::string console_model_code;
    std::string test_method;
    std::string result_summary;
    std::string reviewer;
};

struct CompatibilityResult {
    CompatibilityStatus status{CompatibilityStatus::InvalidInput};
    std::string message;
};

// Exact lookup only. Community claims never become confirmed support.
// Independent states require attributable test metadata and HTTPS evidence.
CompatibilityResult evaluate_firmware(
    ConsoleModel model,
    std::string_view firmware,
    const std::vector<FirmwareRecord>& catalogue);

} // namespace haider::core
