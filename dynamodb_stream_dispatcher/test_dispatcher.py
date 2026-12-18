# -*- coding: utf-8 -*-
import pytest

from .dynamo_stream_dispatcher import DynamoStreamDispatcher


def make_event(*event_names):
    return {
        'Records': [
            {
                'eventName': name,
                'awsRegion': 'us-east-1',
                'eventSourceARN': 'arn:aws:dynamodb:us-east-1:123:table/foo/stream/bar',
                'dynamodb': {},
            }
            for name in event_names
        ]
    }


def test_dispatch_calls_handlers():
    d = DynamoStreamDispatcher(make_event('INSERT', 'REMOVE'))
    d.on_insert.append(lambda r: 'inserted')
    d.on_remove.append(lambda r: 'removed')
    assert d.dispatch() == ['inserted', 'removed']


def test_dispatch_unknown_event_is_skipped():
    d = DynamoStreamDispatcher(make_event('UNKNOWN', 'INSERT'))
    d.on_insert.append(lambda r: 'inserted')
    assert d.dispatch() == ['inserted']


def test_dispatch_handler_attribute_error_is_not_swallowed():
    def handler(r):
        return r.no_such_attribute

    d = DynamoStreamDispatcher(make_event('INSERT'))
    d.on_insert.append(handler)
    with pytest.raises(AttributeError):
        d.dispatch()
