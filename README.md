# Ranger Mini V3.0 · ROS 2 Humble

Ubuntu 22.04에서 AgileX Ranger Mini V3.0 한 대를 연결하고 점검하는 한국어 시운전 패키지입니다. V3용 소스, SDK, 매뉴얼을 함께 제공합니다. 다른 Ranger 모델이나 ROS 1 작업 공간과 섞지 마세요.

**먼저 [Ranger_Mini_V3_ROS2.html](Ranger_Mini_V3_ROS2.html)을 내려받아 브라우저로 여세요.** GitHub에서는 HTML 소스가 보입니다. 그림을 누르면 확대되고, 단계별 명령을 복사할 수 있습니다. ZIP으로 받았다면 전체를 홈 폴더에 풀고 시작하세요. 설치 중에 인터넷이 필요합니다.

## 시작 순서

1. 매뉴얼 01에서 Ubuntu 22.04, ROS 2 Humble, 의존 패키지를 준비합니다.
2. 홈 폴더 아래 작업 공간의 이름을 `ranger_mini_v3_ros2`로 맞춥니다. 루트에서 `bash build.sh`를 실행합니다. 빌드만으로 로봇이 작동하지 않습니다.
3. 매뉴얼 03–04에서 지지대와 비상 정지 수단을 준비하고 후면 Q1, USB–CAN, 500000 bit/s, 상태 수신을 확인합니다.
4. 아래 기본 실행은 CAN 상태만 수신합니다. 매뉴얼 05에서 터미널 B로 상태를 확인하세요.

```bash
cd ~/ranger_mini_v3_ros2
source env.bash
python3 tools/check_can.py can0 && ros2 launch ranger_bringup ranger_mini_v3.launch.py port_name:=can0
```

**실물 시험은 매뉴얼 06의 조건을 모두 충족한 경우에만 진행합니다.** 비상 시 Q2를 누르세요. 기본 실행에서는 /cmd_vel 구독 및 CAN 제어 요청이 꺼져 있습니다. 제어 실행은 저속 시운전용입니다. 현장 운용·자율주행을 시작하기 전에 별도 검증이 필요합니다.

## 구성과 점검

- `src/ugv_sdk`에는 Ranger Mini V3의 CAN 통신에 필요한 SDK 코드만 포함했습니다.
- `src/ranger_msgs`, `src/ranger_base`, `src/ranger_bringup`은 메시지, 드라이버, 단일 실행 파일입니다.
- `tools/check_can.py`는 0x211, 0x221, 0x291을 읽습니다. `tools/wheel_test.py`는 사람이 승인한 경우에 한해 짧은 전진 지령을 보냅니다.
- `python3 -B -m unittest discover -s tests -v`로 하드웨어 없이 상태 판정 코드를 검사합니다.
- [변경 사항 및 원본 버전](THIRD_PARTY.md)과 [ROS 2 코드 라이선스](LICENSE), [SDK 라이선스](src/ugv_sdk/LICENSE)를 함께 보관하세요.

제조사 공식 배포본을 바탕으로 구성한 별도 배포본입니다. 실물 차량, 현장 배선과 펌웨어 조합은 현장 검증이 필요합니다.
