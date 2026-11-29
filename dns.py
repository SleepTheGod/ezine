
#!/usr/bin/env python3

import socket
import select
import sys
import time
import logging

from struct import unpack, pack


_ANSWER_TIME_LIMIT = 1.0

_NAMED_CONF = [
    ["dns1.example.com", "192.0.2.10"],
    ["dns2.example.com", "192.0.2.20"],
]


class DNSData:

    def __init__(self, data):

        self.data = data
        self.name = b""
        self.q_type = None

        try:

            if len(data) < 17:
                self.name = None
                return

            offset = 12

            while offset < len(data):

                length = data[offset]

                self.name += data[offset:offset + 1]
                offset += 1

                if length == 0:
                    break

                if length & 0xC0 or offset + length > len(data):
                    self.name = None
                    return

                self.name += data[offset:offset + length]
                offset += length

            if offset + 4 > len(data):
                self.name = None
                return

            self.q_type = unpack(
                ">H", data[offset:offset + 2]
            )[0]

            if self.q_type != 1:
                self.name = None

        except (ValueError, IndexError, TypeError):
            self.name = None

    def response(self, ip=None):

        if self.name is None:
            return None

        packet = bytearray()

        # Transaction ID
        packet += self.data[0:2]

        # Response flags
        packet += b"\x84\x10"

        # Question count
        packet += b"\x00\x01"

        # Answer count
        packet += b"\x00\x01"

        # Authority and additional records
        packet += b"\x00\x00"
        packet += b"\x00\x00"

        # Question
        packet += self.name
        packet += b"\x00\x01"
        packet += b"\x00\x01"

        # Answer name pointer
        packet += b"\xc0\x0c"

        if ip is None:

            # CNAME response
            packet += b"\x00\x05"
            packet += b"\x00\x01"

            # TTL
            packet += b"\x00\x00\x00\x01"

            cname = b"\x01x" + self.name

            packet += pack(">H", len(cname))
            packet += cname

        else:

            # A response
            packet += b"\x00\x01"
            packet += b"\x00\x01"

            # TTL
            packet += b"\x00\x00\x00\x01"

            packet += b"\x00\x04"

            try:
                packet += socket.inet_aton(ip)
            except OSError:
                return None

        return bytes(packet)


class DNSServer:

    def __init__(self):

        self.is_r = []
        self.is_w = []
        self.is_e = []

        self.targets = []
        self.named_conf = []

        self.s = None

        for hostname, ip in _NAMED_CONF:

            encoded_name = bytearray()

            labels = hostname.rstrip(".").split(".")

            for label in labels:

                label_bytes = label.encode("ascii")

                if not label_bytes or len(label_bytes) > 63:
                    raise ValueError(
                        "Invalid DNS hostname: " + hostname
                    )

                encoded_name.append(len(label_bytes))
                encoded_name.extend(label_bytes)

            encoded_name.append(0)

            self.named_conf.append(
                [bytes(encoded_name), ip]
            )

    def run(self):

        self.s = socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM
        )

        self.s.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        self.s.bind(("", 53))

        self.is_r.append(self.s)

        logging.info("DNS server listening on UDP port 53")

        try:

            while True:

                r, w, e = select.select(
                    self.is_r,
                    self.is_w,
                    self.is_e,
                    1.0
                )

                if not r:
                    continue

                try:

                    data, addr = self.s.recvfrom(1024)

                except OSError as exc:

                    logging.warning(
                        "Socket error: %s",
                        exc
                    )

                    continue

                if len(data) < 12:
                    continue

                p = DNSData(data)

                if p.name is None:
                    continue

                found = False

                # Look up configured hostname
                for hostname, ip in self.named_conf:

                    if p.name == hostname:

                        found = True

                        response = p.response(ip)

                        if response is not None:

                            self.s.sendto(
                                response,
                                addr
                            )

                            logging.info(
                                "%s:%s queried configured hostname",
                                addr[0],
                                addr[1]
                            )

                        break

                if found:
                    continue

                # Unknown hostname
                # Return a DNS negative response.
                response = bytearray(data)

                # Response flags and NXDOMAIN
                response[2:4] = b"\x84\x03"

                # Clear answer, authority and additional counts
                response[6:12] = (
                    b"\x00\x00" +
                    b"\x00\x00" +
                    b"\x00\x00"
                )

                self.s.sendto(
                    bytes(response),
                    addr
                )

                logging.info(
                    "Unknown hostname request from %s:%s",
                    addr[0],
                    addr[1]
                )

        except KeyboardInterrupt:

            logging.info("Ctrl-C received, leaving...")

        finally:

            self.close()

    def close(self):

        if self.s is not None:

            try:
                self.s.close()

            except OSError:
                logging.exception("Socket close failed")

            self.s = None


if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s"
    )

    dns_srv = DNSServer()

    try:

        dns_srv.run()

    except PermissionError:

        logging.error(
            "Root privileges required to bind UDP port 53."
        )

    except OSError:

        logging.exception(
            "DNS server error"
        )

    finally:

        dns_srv.close()
