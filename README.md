dynamodb_stream_dispatcher
--------------------------

[![Python package](https://github.com/higanworks/dynamodb_stream_dispatcher/actions/workflows/pythonpackage.yml/badge.svg)](https://github.com/higanworks/dynamodb_stream_dispatcher/actions/workflows/pythonpackage.yml)
[![PyPI](https://img.shields.io/pypi/v/dynamodb-stream-dispatcher)](https://pypi.org/project/dynamodb-stream-dispatcher/)

A tiny, pure-Python helper for **AWS Lambda functions triggered by DynamoDB Streams**.
It routes each stream record to your handler by event type (`INSERT` / `MODIFY` / `REMOVE`)
and hands you the record already deserialized into plain Python values
(no more `{"S": "..."}` / `{"N": "..."}` attribute-value dicts).

- Register one or more handlers per event type
- `old` / `new` images are deserialized with boto3's `TypeDeserializer`
  (including binary `B` / `BS` values)
- Handler return values are collected and returned from `dispatch()`
- No dependencies of its own; it uses the `boto3` already available in the Lambda runtime

## Quick start

```python
from dynamodb_stream_dispatcher import DynamoStreamDispatcher


def on_insert(rec):
    print(rec.source_table, rec.new)


def on_modify(rec):
    print(rec.old, "->", rec.new)


def lambda_handler(event, context):
    ds = DynamoStreamDispatcher(event)
    ds.on_insert.append(on_insert)
    ds.on_modify.append(on_modify)
    return ds.dispatch()
```

## Install

```
cd your/lambda_function/dir
pip install dynamodb-stream-dispatcher -t ./
```

`boto3` is not installed as a dependency (it is provided by the Lambda runtime).
Install it yourself when running outside Lambda, e.g. in tests.

## Usage

1. Create functions that take a record.
2. Append them to `on_insert`, `on_modify` and/or `on_remove` of a `DynamoStreamDispatcher` instance.
3. Call `DynamoStreamDispatcher.dispatch()` to execute the functions for each record by its event.

See the [example](./example/lambda_function/) for a complete Lambda function.

### Handler functions

A handler receives a `DeRecord`, the deserialized record:

|variable|type|description|example|
|----|----|----|----|
|event_name|string |action of updates |`INSERT` / `MODIFY` / `REMOVE` |
|region|string |AWS Region of Table |`us-west-2` |
|source_table|string| name of Table|`ExampleTableWithStream` |
|old|dict |deserialized OldImage |`{'Message': 'This item has changed', 'Id': Decimal('101')}` |
|new|dict |deserialized NewImage |`{'Message': 'This item has changed', 'Id': Decimal('101')}` |
|raw|dict |raw source of record | - |

```python
def yourfunc(rec):
    ## code to handle event
```

`old` / `new` are empty dicts when the stream view type does not include that image
(for example, `old` on `INSERT`).

### Dispatching

- `dispatch()` runs the handlers of every record in order and returns a list of their return values.
- Records with an unknown event name are skipped (a message is printed).
- Exceptions raised in a handler are not caught. Let them propagate to make the Lambda invocation fail
  (and the stream batch be retried), or handle them in your handler.

## Test

```
$ pytest -p no:warnings -v dynamodb_stream_dispatcher
```

## Changelog

See [CHANGELOG.md](./CHANGELOG.md).

## Contributing

1. Fork it ( https://github.com/higanworks/dynamodb_stream_dispatcher/fork )
2. Create your feature branch (`git checkout -b my-new-feature`)
3. Commit your changes (`git commit -am 'Add some feature'`)
4. Push to the branch (`git push origin my-new-feature`)
5. Create a new Pull Request
