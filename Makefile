# APAPR course material: slides (pandoc/beamer) and demo notebooks (FLM local models).
# The FLM stack (~/git/flm) provides the local models: chat gemma4-it:e2b, embeddings embed-gemma:300m.
.PHONY: all clean check venv notebooks run-notebooks run-notebooks-full flm-up flm-wait flm-check flm-down flm-status

# Local models for the demos: FastFlowLM stack (compose in FLM_DIR): chat gemma4-it:e2b,
# embeddings embed-gemma:300m, speech whisper-v3:turbo, OpenAI-compatible at FLM_URL.
FLM_DIR ?= $(HOME)/git/flm
FLM_URL ?= http://localhost:52625/v1

# Python environment for the demo notebooks: venv + pip (pyproject.toml, package apapr in src/)
VENV ?= venv
venv:
	python3 -m venv $(VENV)
	$(VENV)/bin/pip install -q --upgrade pip
	$(VENV)/bin/pip install -q -e .

# Notebooks: one folder per class (notebooks/01-foundations), numbered in the order they are run. Build the .ipynb from the percent sources
NB_BUILD := $(HOME)/.agents/skills/notebooks/scripts/nb_build.py
notebooks:
	@cd notebooks && for f in */[0-9]*.py; do \
		if [ -x $(NB_BUILD) ]; then $(NB_BUILD) $$f $${f%.py}.ipynb; else ../$(VENV)/bin/jupytext --to ipynb $$f -o $${f%.py}.ipynb; fi; done

# Run the class-01 notebooks headless; outputs go to /tmp/apapr-nb, never into the repo.
# Live mode: about 2 minutes in total. run-notebooks-full (APAPR_FULL=1) refreshes the slide plots and saved results.
NB01 := 01_mnist_layers 02_embeddings 03_latent_movies 04_attention_fibonacci 05_compounding_hallucination 06_memory_loss 07_history_tampering 09_curse_of_dimensionality
NB02 := 01_outline_skill
run-notebooks: flm-up
	@mkdir -p /tmp/apapr-nb; cd notebooks/01-foundations && for f in $(NB01); do \
		echo "== $$f"; ../../$(VENV)/bin/jupyter nbconvert --execute --to notebook $$f.ipynb --output-dir /tmp/apapr-nb --ExecutePreprocessor.timeout=3600 || exit 1; done
	@mkdir -p /tmp/apapr-nb; cd notebooks/02-structuring && for f in $(NB02); do \
		echo "== $$f"; ../../$(VENV)/bin/jupyter nbconvert --execute --to notebook $$f.ipynb --output-dir /tmp/apapr-nb --ExecutePreprocessor.timeout=3600 || exit 1; done

run-notebooks-full: flm-up
	@mkdir -p /tmp/apapr-nb; cd notebooks/01-foundations && for f in $(NB01); do \
		echo "== $$f (full)"; APAPR_FULL=1 ../../$(VENV)/bin/jupyter nbconvert --execute --to notebook $$f.ipynb --output-dir /tmp/apapr-nb --ExecutePreprocessor.timeout=7200 || exit 1; done
	@mkdir -p /tmp/apapr-nb; cd notebooks/02-structuring && for f in $(NB02); do \
		echo "== $$f (full)"; APAPR_FULL=1 ../../$(VENV)/bin/jupyter nbconvert --execute --to notebook $$f.ipynb --output-dir /tmp/apapr-nb --ExecutePreprocessor.timeout=7200 || exit 1; done

all clean:
	@$(MAKE) -C slides $@; \
	exit $$?

# Deck checks (the trainer's teaching-slides skill): markdown lint, then overflow on the built PDFs
SK := $(HOME)/.agents/skills/teaching-slides/scripts
check: all
	@if [ -d $(SK) ]; then \
		cd slides && for f in [0-9]*.md; do uv run $(SK)/mdslides.py check $$f; done && for f in [0-9]*.pdf; do uv run $(SK)/slide_overflow.py $$f; done; \
	else echo "make check needs the teaching-slides skill ($(SK)); the decks themselves build with 'make'"; fi

flm-up:
	@cd $(FLM_DIR) && docker compose up -d flm
	@$(MAKE) --no-print-directory flm-wait
	@$(MAKE) --no-print-directory flm-check

flm-wait:
	@for i in $$(seq 60); do curl -sf $(FLM_URL)/models >/dev/null && exit 0; sleep 2; done; \
	echo "FLM not ready after 120 s: docker logs flm"; exit 1

flm-check:
	@ok() { curl -s -m 120 $(FLM_URL)/chat/completions -H 'content-type: application/json' \
		-d '{"model":"gemma4-it:e2b","max_tokens":5,"messages":[{"role":"user","content":"hi"}]}' | grep -q '"choices"'; }; \
	for try in 1 2; do \
		ok && { echo "FLM ready at $(FLM_URL) (chat answers)"; exit 0; }; \
		echo "FLM does not answer (NPU stalled): restarting ($$try/2)"; \
		(cd $(FLM_DIR) && docker compose restart flm >/dev/null); $(MAKE) --no-print-directory flm-wait || exit 1; \
	done; echo "FLM still does not answer: docker logs flm"; exit 1

flm-down:
	@cd $(FLM_DIR) && docker compose stop flm

flm-status:
	@curl -sf $(FLM_URL)/models | python3 -c 'import sys,json; print("\n".join(m["id"] for m in json.load(sys.stdin)["data"]))' \
	|| echo "FLM is down (make flm-up)"
