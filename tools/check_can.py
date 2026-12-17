#!/usr/bin/env python3
"""Read V3 status without transmitting any CAN commands. Linux SocketCAN."""
import argparse
import socket
import struct
import sys
import time

FMT = struct.Struct("=IB3x8s")
TARGETS = {0x211: 8, 0x221: 8, 0x291: 2}


def assess(samples, require_can=False):
    missing = [f"{k:03X}" for k in TARGETS if len(samples.get(k, ())) < 3]
    if missing:
        return False, "반복 수신 부족 " + ", ".join(missing)
    stat = samples[0x211][-1]
    motion = samples[0x291][-1]
    v = int.from_bytes(stat[2:4], 'big') / 10
    err = int.from_bytes(stat[4:8], 'big')
    msg = (f"vehicle={stat[0]} control={stat[1]} voltage={v:.1f} V "
           f"error=0x{err:08X} mode={motion[0]} changing={motion[1]}")
    for rec in samples[0x211]:
        if rec[0] or any(rec[4:]) or not 450 <= int.from_bytes(rec[2:4], 'big') <= 540:
            return False, msg + " | 상태·전압·오류 확인"
        if require_can and rec[1] != 1:
            return False, msg + " | CAN 제어 모드가 아닙니다."
    if any(any(rec[:4]) for rec in samples[0x221]):
        return False, msg + " | 정지 상태를 확인하세요."
    if require_can and any(rec[:2] != bytes([0, 0]) for rec in samples[0x291]):
        return False, msg + " | 정지한 기본 조향 모드가 필요합니다."
    return True, msg


def read_frames(port):
    samples = {k: [] for k in TARGETS}
    last = {}
    with socket.socket(socket.PF_CAN, socket.SOCK_RAW, socket.CAN_RAW) as sock:
        sock.bind((port,))
        sock.settimeout(0.10)
        end = time.monotonic() + 1.2
        while time.monotonic() < end:
            try:
                ident, size, data = FMT.unpack(sock.recv(FMT.size))
            except socket.timeout:
                continue
            if ident in TARGETS and TARGETS[ident] <= size <= 8:
                samples[ident].append(data[:size])
                last[ident] = time.monotonic()
    for k in TARGETS:
        if time.monotonic() - last.get(k, -1) > 0.2:
            samples[k] = []
    return samples


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("port", nargs="?", default="can0")
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    if not hasattr(socket, 'PF_CAN'):
        sys.exit("Linux SocketCAN 환경에서 실행하세요.")
    try:
        samples = read_frames(args.port)
    except OSError as exc:
        sys.exit(f"STOP | {args.port} | {exc}")
    print(args.port, *(f"{k:03X}={len(v)}" for k, v in samples.items()))
    ok, message = assess(samples, args.control)
    print(message)
    if not ok:
        sys.exit("STOP | 원인을 확인한 후 다시 점검하세요.")
    print("CONTROL CHECK OK" if args.control else "CAN RX OK")


if __name__ == '__main__':
    main()
