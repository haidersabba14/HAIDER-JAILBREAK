#include "haider/core/firmware.hpp"
#include "haider/core/version.hpp"

namespace haider::core {

CompatibilityResult evaluate_firmware(
    ConsoleModel model,
    std::string_view firmware,
    const std::vector<FirmwareRecord>& catalogue) {
    if (!is_valid_version(firmware)) {
        return {CompatibilityStatus::InvalidInput,
                "Firmware version is malformed; use dotted numeric notation."};
    }

    const FirmwareRecord* match = nullptr;
    for (const auto& record : catalogue) {
        if (record.model == model && record.firmware == firmware) {
            if (match != nullptr) {
                return {CompatibilityStatus::Unverified,
                        "Catalogue contains duplicate entries; compatibility is withheld."};
            }
            match = &record;
        }
    }

    if (match == nullptr) {
        return {CompatibilityStatus::NotListed,
                "This exact model and firmware pair is not listed in the local catalogue."};
    }

    if (match->evidence != EvidenceState::Confirmed ||
        match->source_url.empty() || match->verified_on.empty()) {
        return {CompatibilityStatus::Unverified,
                "A catalogue entry exists, but verified evidence and provenance are incomplete."};
    }

    return {CompatibilityStatus::Confirmed,
            "Catalogue marks this exact pair as confirmed; review its cited evidence before relying on it."};
}

} // namespace haider::core
