.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1638 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1638 demo
grafico:
	./bin/ara1638 grafico assets/grafico.svg
serve:
	./bin/ara1638 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1638 grafico /tmp/ara1638-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1638-grafico-check.svg
	./bin/ara1638 demo > /dev/null
	./bin/ara1638 explore exemplo/entrada.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
