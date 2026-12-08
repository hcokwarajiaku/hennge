
import time
import hmac
import hashlib
import struct


def generate_totp(userid):
    # Shared secret: userid + HENNGE challenge suffix
    secret = (userid + "HENNGECHALLENGE004").encode("ascii")

    # RFC 6238: 30-second time step, T0 = 0
    counter = int(time.time()) // 30
    message = struct.pack(">Q", counter)

    # HMAC-SHA-512
    digest = hmac.new(
        secret,
        message,
        hashlib.sha512
    ).digest()

    # RFC 4226 dynamic truncation
    offset = digest[-1] & 0x0F

    binary_code = struct.unpack(
        ">I",
        digest[offset:offset + 4]
    )[0] & 0x7FFFFFFF

    # Generate a 10-digit OTP
    otp = binary_code % (10 ** 10)

    return str(otp).zfill(10)


if __name__ == "__main__":
    email = input("Enter your HENNGE email: ").strip()
    print("TOTP:", generate_totp(email))
