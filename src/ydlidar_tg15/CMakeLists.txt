cmake_minimum_required(VERSION 3.8)
project(ydlidar_tg15)

find_package(ament_cmake REQUIRED)

install(DIRECTORY launch config
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
