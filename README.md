# Ranger Mini V3.0 · ROS 2 Humble

Ubuntu 22.04에서 AgileX Ranger Mini V3.0 한 대를 연결하고 점검하는 한국어 시운전 패키지입니다. V3용 소스, SDK, 매뉴얼을 함께 제공합니다. 다른 Ranger 모델이나 ROS 1 작업 공간과 섞지 마세요.

**먼저 [Ranger_Mini_V3_ROS2.html](Ranger_Mini_V3_ROS2.html)을 내려받아 브라우저로 여세요.** GitHub에서는 HTML 소스가 보입니다. 그림을 누르면 확대되고, 단계별 명령을 복사할 수 있습니다. ZIP 배포본에도 같은 매뉴얼이 들어 있습니다. 설치 중에 인터넷이 필요합니다.

## 처음 설치할 때

1. 매뉴얼 01과 02를 따라 ROS 2 Humble과 빌드 도구를 설치합니다.
2. ZIP을 받았다면 홈 폴더에 압축을 풉니다. Git으로 받았다면 이 단계는 건너뜁니다.
3. 아래 명령은 통신용 SDK와 ROS 2 패키지 세 개를 빌드합니다. 로봇 전원은 꺼 두어도 됩니다.

```bash
bash ~/ranger_mini_v3_ros2/build.sh
```

## 상태 수신 시작

차체를 고정하고 매뉴얼 03과 04에 따라 USB–CAN을 연결합니다. 아래 예시는 로봇 전용 포트가 `can0`인 경우입니다.

차체에 구동 명령을 보내지 않고 통신과 정지 상태를 자동으로 점검합니다. 오류가 나면 매뉴얼 08을 참고하세요.

```bash
python3 ~/ranger_mini_v3_ros2/tools/check_can.py can0
```

현재 터미널에서 ROS 2와 V3 패키지를 사용할 수 있도록 환경을 불러옵니다.

```bash
source ~/ranger_mini_v3_ros2/env.bash
```

차체의 상태를 ROS 2로 전달하는 드라이버를 실행합니다. 이 창을 켜 두고, 종료할 때는 `Ctrl+C`를 누릅니다.

```bash
ros2 launch ranger_bringup ranger_mini_v3.launch.py port_name:=can0
```

**실물 시험은 매뉴얼 06의 조건을 모두 충족한 경우에만 진행합니다.** 비상 시 Q2를 누르세요. 기본 실행에서는 /cmd_vel 구독 및 CAN 제어 요청이 꺼져 있습니다. 제어 실행은 저속 시운전용입니다. 현장 운용·자율주행을 시작하기 전에 별도 검증이 필요합니다.

## 구성과 점검

- `src/ugv_sdk`에는 Ranger Mini V3의 CAN 통신에 필요한 SDK 코드만 포함했습니다.
- `src/ranger_msgs`, `src/ranger_base`, `src/ranger_bringup`은 메시지, 드라이버, 단일 실행 파일입니다.
- `tools/check_can.py`는 0x211, 0x221, 0x291을 읽습니다. `tools/wheel_test.py`는 사람이 승인한 경우에 한해 짧은 전진 지령을 보냅니다.
- [변경 사항 및 원본 버전](THIRD_PARTY.md)과 [ROS 2 코드 라이선스](LICENSE), [SDK 라이선스](src/ugv_sdk/LICENSE)를 함께 보관하세요.

제조사 공식 배포본을 바탕으로 구성한 별도 배포본입니다. 실물 차량, 현장 배선과 펌웨어 조합은 현장 검증이 필요합니다.
