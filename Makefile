.PHONY: build clean release

VERSION := $(shell sed -n "s/.*version='\(.*\)'.*/\1/p" setup.py)

# Build sdist and wheel into dist/
build:
	uv build

# Remove build artifacts
clean:
	rm -rf build dist *.egg-info

# Build and upload the current version to PyPI
# (set UV_PUBLISH_TOKEN to a PyPI API token)
release: clean build
	uv publish dist/dynamodb_stream_dispatcher-$(VERSION)*
