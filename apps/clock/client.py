import requests
import os
import logging

from ..clock.encoding import encode_bytes, decode_string, parse_event

CLOCK_IP = os.getenv("CLOCK_IP")
UNAME = os.getenv("UNAME")
PWORD = os.getenv("PWORD")

logger = logging.getLogger(__name__)

class ClockClient():
    def __init__(self):
        self.session = requests.Session()


    def connect(self):
        response = self.session.get(f"{CLOCK_IP}", timeout=5)

        logger.info("Connected to master clock.")

        return response


    def login(self):
        response = self.session.get(
            f"{CLOCK_IP}/auth.htm", 
            params={
                "t997": UNAME,
                "t998": PWORD
			},
            timeout=5
        )

        logger.info("Logged in to master clock.")

        return response

    def get_schedule_data(self):
        response = self.session.get(
            f"{CLOCK_IP}/events.b64",
            timeout=5
        )

        response.raise_for_status()

        logger.info("Obtained schedule data from clock.")

        encoded_events = response.text.split(",")

        decoded_events = []

        for encoded_event in encoded_events:
            if encoded_event:
                decoded_event = decode_string(encoded_event)
                decoded_events.append(decoded_event)

        if all(len(event) == 18 for event in decoded_events):
            return [parse_event(raw_event) for raw_event in decoded_events]
        else:
            raise ValueError("Houston, we have a validation problem.")

    def push_schedule(self):
        pass
