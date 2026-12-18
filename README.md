# Ranger Mini V3.0 · ROS 2 Humble

Ubuntu 22.04에서 AgileX Ranger Mini V3.0을 연결하는 두 가지 방법입니다. **아래에서 하나만 선택하세요.** 같은 이름의 ROS 패키지가 겹치므로 한 터미널에 두 작업 공간을 함께 불러오지 마세요.

| 설치 방법 | 언제 선택하나요? | 한국어 매뉴얼 다운로드 |
| --- | --- | --- |
| AgileX 공식 GitHub | Nav2 연동, 제조사 지원, 이후 개발까지 고려할 때 | [공식 저장소 기준 HTML](https://raw.githubusercontent.com/woojin0104/ranger_mini_v3_ros2/main/Ranger_Mini_V3_ROS2_AgileX_KO.html) |
| 이 저장소 | V3 실행 파일과 필요한 SDK 소스를 한 번에 받을 때 | [V3 패키지 기준 HTML](https://raw.githubusercontent.com/woojin0104/ranger_mini_v3_ros2/main/Ranger_Mini_V3_ROS2.html) |

링크를 우클릭해 **다른 이름으로 링크 저장**을 선택하고, 저장한 HTML을 브라우저로 여세요. 두 매뉴얼에는 사진과 복사 가능한 명령어가 들어 있습니다.

## 이 저장소의 구성

- 제조사 ROS 2 드라이버, V3 launch, 메시지, 통신 코드는 [기준 커밋](THIRD_PARTY.md)의 원본과 같습니다.
- `ranger_base`와 `ranger_bringup`에는 V3 launch만 남겼습니다. 공용 소스의 모델 선택 코드는 유지했습니다.
- `ugv_sdk`는 Ranger와 SocketCAN에 필요한 원본 파일을 모아 빌드합니다. SDK 빌드 설정과 설치 보조 스크립트는 별도로 구성했습니다.
- Nav2, 센서 드라이버, 지도, 위치 추정 설정은 포함하지 않습니다.

## 기존 사용자 안내

이 버전부터 드라이버를 실행하면 CAN 제어를 요청하고 `/cmd_vel`을 구독합니다. 이전 배포본의 별도 승인, 저속 제한, 명령 중단 시 정지 요청 기능은 없습니다. 제조사 동작을 따릅니다. 이전 버전의 빌드 결과와 섞이지 않도록 새 폴더에 받아 빌드하세요.

## V3 패키지 빠른 실행

ROS 2 Humble과 매뉴얼 02의 의존성을 설치한 뒤 이 저장소를 빌드합니다.

```bash
git clone https://github.com/woojin0104/ranger_mini_v3_ros2.git ~/ranger_mini_v3_ros2
bash ~/ranger_mini_v3_ros2/build.sh
```

매뉴얼 03~05에 따라 네 바퀴를 띄우고 차체를 고정합니다. 비상 정지 담당자를 배치하고 다른 PC를 포함해 기존 속도 명령을 중단하세요. 로봇 전용 CAN 포트를 500 kbit/s로 설정한 뒤 SWB를 위로 올립니다.

터미널 A에서 드라이버를 실행합니다. 아래 예시의 포트는 `can0`입니다.

```bash
source ~/ranger_mini_v3_ros2/env.bash
ros2 launch ranger_bringup ranger_mini_v3.launch.py port_name:=can0
```

터미널 B에서 키보드 조작을 시작합니다.

```bash
source ~/ranger_mini_v3_ros2/env.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

영문 소문자 `k`로 정지하고 실제로 멈췄는지 확인하세요. 키를 놓는 것만으로 정지한다고 가정하지 마세요. 비상 시 즉시 후면 Q2를 누르세요.

## 개발 시 참고

- 속도 명령은 `/cmd_vel` (`geometry_msgs/msg/Twist`), 오도메트리는 `/odom` (`nav_msgs/msg/Odometry`)입니다.
- V3 launch 기본값은 `publish_odom_tf:=false`입니다. 차체 드라이버가 `odom → base_link` 변환을 담당할 때만 true를 사용하세요. EKF 등과 중복 발행하지 마세요.
- ROS 도메인과 네트워크 범위는 사용자 설정을 유지합니다. 기존 버전에서 환경을 불러왔다면 새 터미널에서 시작하세요.
- 빌드 테스트는 실제 차량의 동작과 정지를 검증하지 않습니다. 현장에서 펌웨어와 장비 구성을 확인하세요.

[원본·라이선스·포함 범위](THIRD_PARTY.md) · [ROS 2 라이선스](LICENSE) · [SDK 라이선스](src/ugv_sdk/LICENSE)
