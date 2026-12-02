# Student guides (pandoc + xelatex): make, or make guide_skill_mcp_en.pdf
GUIDES := guide_skill_mcp_en guide_skill_mcp_pt guide_class03_en guide_class04_en
.PHONY: all
all: $(addsuffix .pdf,$(GUIDES))
%.pdf: %.md
	pandoc $< -o $@ --pdf-engine=xelatex -V geometry:margin=2.2cm -V fontsize=11pt \
	  -V colorlinks=true --highlight-style=tango -V monofont="DejaVu Sans Mono"
