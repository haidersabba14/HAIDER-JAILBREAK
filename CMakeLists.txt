cmake_minimum_required(VERSION 3.20)
project(haider_jailbreak_core VERSION 0.3.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_library(haider_core STATIC
  core/src/version.cpp
  core/src/diagnostics.cpp
  core/src/firmware.cpp
)
target_include_directories(haider_core PUBLIC core/include)

include(CTest)
if(BUILD_TESTING)
  add_executable(haider_core_tests tests/core/version_test.cpp)
  target_link_libraries(haider_core_tests PRIVATE haider_core)
  add_test(NAME haider_core_version_tests COMMAND haider_core_tests)

  add_executable(haider_diagnostics_tests tests/core/diagnostics_test.cpp)
  target_link_libraries(haider_diagnostics_tests PRIVATE haider_core)
  add_test(NAME haider_diagnostics_tests COMMAND haider_diagnostics_tests)

  add_executable(haider_firmware_tests tests/core/firmware_test.cpp)
  target_link_libraries(haider_firmware_tests PRIVATE haider_core)
  add_test(NAME haider_firmware_tests COMMAND haider_firmware_tests)
endif()
