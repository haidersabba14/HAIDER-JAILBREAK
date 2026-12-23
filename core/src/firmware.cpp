#include "haider/core/firmware.hpp"
#include "haider/core/version.hpp"

#include <cctype>

namespace haider::core {
namespace {

bool valid_https_url(std::string_view value) {
    constexpr std::string_view prefix = "https://";
    if (value.size() <= prefix.size() || value.substr(0, prefix.size()) != prefix)
        return false;
    const auto end = value.find_first_of("/?#", prefix.size());
    const auto host = value.substr(prefix.size(),
        end == std::string_view::npos ? value.size() - prefix.size() : end - prefix.size());
    if (host.empty() || host.front() == '.' || host.back() == '.') return false;
    for (unsigned char ch : value) {
        if (std::isspace(ch) || ch == '\\') return false;
    }
    return true;
}

bool valid_date(std::string_view value) {
    if (value.size() != 10 || value[4] != '-' || value[7] != '-') return false;
    for (std::size_t i = 0; i < value.size(); ++i) {
        if (i != 4 && i != 7 && !std::isdigit(static_cast<unsigned char>(value[i])))
            return false;
    }
    const int year = (value[0] - '0') * 1000 + (value[1] - '0') * 100 +
                     (value[2] - '0') * 10 + (value[3] - '0');
    const int month = (value[5] - '0') * 10 + (value[6] - '0');
    const int day = (value[8] - '0') * 10 + (value[9] - '0');
    if (year < 1 || month < 1 || month > 12 || day < 1) return false;
    constexpr int days[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int maximum = days[month - 1];
    const bool leap = (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
    if (month == 2 && leap) maximum = 29;
    return day <= maximum;
}

bool nonempty(std::string_view value) {
    return !value.empty() && value.find_first_not_of(" \t\r\n") != std::string_view::npos;
}

} // namespace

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

    switch (match->evidence) {
    case EvidenceState::Unknown:
    case EvidenceState::Researching:
        return {CompatibilityStatus::Unverified,
                "A record exists, but there is not enough reviewed evidence."};

    case EvidenceState::CommunityReported:
        if (!valid_https_url(match->source_url)) {
            return {CompatibilityStatus::Unverified,
                    "Community evidence is missing a valid HTTPS source."};
        }
        return {CompatibilityStatus::CommunityResearchOnly,
                "Community research only; this is not a device test or jailbreak confirmation."};

    case EvidenceState::IndependentlyTested:
    case EvidenceState::Reproduced:
        if (!valid_https_url(match->source_url) || !valid_date(match->verified_on) ||
            !nonempty(match->test_id) || !nonempty(match->console_model_code) ||
            !nonempty(match->test_method) || !nonempty(match->result_summary) ||
            !nonempty(match->reviewer)) {
            return {CompatibilityStatus::Unverified,
                    "Independent evidence is incomplete; required test metadata or provenance is missing."};
        }
        if (match->evidence == EvidenceState::IndependentlyTested) {
            return {CompatibilityStatus::IndependentlyTested,
                    "An attributable test record exists; this does not prove jailbreak functionality."};
        }
        return {CompatibilityStatus::Reproduced,
                "A reproduced test record exists; this does not prove jailbreak functionality."};
    }

    return {CompatibilityStatus::Unverified, "Unknown evidence state; compatibility is withheld."};
}

} // namespace haider::core
