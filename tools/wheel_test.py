#!/usr/bin/env python3
"""One supervised, time-limited wheel test. Run on a secured stand only."""
import sys
import time
from check_can import assess, read_frames


def ready(s):
    return (s.vehicle_state == 0 and s.control_mode == 1 and s.error_code == 0
            and 45 <= s.battery_voltage <= 54 and s.motion_mode == 0)


def main():
    if not sys.stdin.isatty():
        sys.exit("대화형 터미널에서만 실행할 수 있습니다.")
    port = sys.argv[1] if len(sys.argv) == 2 else "can0"
    if len(sys.argv) > 2:
        sys.exit("사용법: python3 tools/wheel_test.py can0")
    import rclpy
    from geometry_msgs.msg import Twist
    from ranger_msgs.msg import SystemState
    from rclpy.signals import SignalHandlerOptions

    rclpy.init(args=[], signal_handler_options=SignalHandlerOptions.NO)
    node = rclpy.create_node("v3_wheel_test")
    status = [None, 0.0]

    def update(s):
        status[:] = [s, time.monotonic()]

    node.create_subscription(SystemState, "/system_state", update, 1)
    pub = None
    try:
        print("지지대에 차체 고정 · 네 바퀴 공중 · 주변 통제 · 비상 정지 담당자 대기")
        print("전진 방향 0.05 m/s, 최대 0.5초를 목표로 명령합니다. 위험하면 즉시 Q2.")
        if input("준비 완료 시 대문자 RUN 입력 후 Enter, 그 외 취소 > ").strip() != "RUN":
            print("취소했습니다.")
            return
        ok, msg = assess(read_frames(port), True)
        print(msg)
        if not ok:
            sys.exit("STOP | CAN 점검 실패")
        until = time.monotonic() + 1.0
        while time.monotonic() < until:
            rclpy.spin_once(node, timeout_sec=0.04)
        subs = node.get_subscriptions_info_by_topic("/cmd_vel")
        if (node.count_publishers("/cmd_vel") or len(subs) != 1 or
                subs[0].node_name != 'ranger_base_node' or
                node.count_publishers("/system_state") != 1):
            sys.exit("STOP | 드라이버 또는 다른 발행자를 확인하세요.")
        if time.monotonic() - status[1] > 0.15 or not ready(status[0]):
            sys.exit("STOP | 최신 정상 상태를 확인할 수 없습니다.")
        pub = node.create_publisher(Twist, "/cmd_vel", 1)
        until = time.monotonic() + 1.0
        while time.monotonic() < until:
            rclpy.spin_once(node, timeout_sec=0.02)
        cmd = Twist()
        cmd.linear.x = 0.05
        print("휠 시험 중")
        deadline = time.monotonic() + 0.5
        while time.monotonic() < deadline:
            rclpy.spin_once(node, timeout_sec=0)
            if (pub.get_subscription_count() != 1 or node.count_publishers("/cmd_vel") != 1
                    or time.monotonic() - status[1] > 0.15 or not ready(status[0])):
                sys.exit("STOP | 연결 또는 상태 변화")
            if time.monotonic() < deadline:
                pub.publish(cmd)
            time.sleep(0.018)
    except KeyboardInterrupt:
        print("사용자가 시험을 중단했습니다.")
    finally:
        if pub is not None and rclpy.ok():
            for _ in range(20):
                pub.publish(Twist())
                time.sleep(0.02)
            print("0 속도 명령 전송 완료. 실제 정지를 눈으로 확인하세요. 움직이면 즉시 Q2.")
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
