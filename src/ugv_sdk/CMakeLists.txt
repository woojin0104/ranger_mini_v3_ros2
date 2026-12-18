# Build only upstream Ranger and SocketCAN sources. See THIRD_PARTY.md
cmake_minimum_required(VERSION 3.10)
project(ugv_sdk VERSION 0.8.0 LANGUAGES C CXX)
find_package(Threads REQUIRED)
add_library(ugv_sdk STATIC
  src/mobile_robot/ranger_robot.cpp
  src/async_port/async_can.cpp
  src/protocol_v2/agilex_msg_parser_v2.c
  src/protocol_v2/protocol_v2_parser.cpp)
target_link_libraries(ugv_sdk PUBLIC Threads::Threads)
target_compile_definitions(ugv_sdk PUBLIC ASIO_ENABLE_OLD_SERVICES)
target_compile_features(ugv_sdk PUBLIC cxx_std_14)
target_include_directories(ugv_sdk PUBLIC
  $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
  $<INSTALL_INTERFACE:include>
  PRIVATE src)
install(TARGETS ugv_sdk EXPORT ugv_sdkTargets ARCHIVE DESTINATION lib)
install(DIRECTORY include/ugv_sdk DESTINATION include)
install(EXPORT ugv_sdkTargets DESTINATION lib/cmake/ugv_sdk)
install(FILES cmake/ugv_sdkConfig.cmake.in DESTINATION lib/cmake/ugv_sdk RENAME ugv_sdkConfig.cmake)
install(FILES LICENSE package.xml DESTINATION share/ugv_sdk)
