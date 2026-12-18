# -*- coding: utf-8 -*-

from .derecord import DeRecord


class DynamoStreamDispatcher:
    def __init__(self, event):
        self.on_insert = []
        self.on_remove = []
        self.on_modify = []
        self.records = []

        for r in event['Records']:
            self.records.append(DeRecord(r))

        self.raw = event

    def dispatch(self):
        """
        synced dispatcher
        """
        results = []
        for r in self.records:
            runners = getattr(self, 'on_' + r.event_name.lower(), None)
            if runners is None:
                print("Unknown event " + r.event_name)
                continue
            for runner in runners:
                results.append(runner(r))

        return results
