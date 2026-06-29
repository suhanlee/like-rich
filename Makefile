.PHONY: validate sample-report secret-scan

validate:
	./scripts/score_candidates.py examples/sample_company_cards.json --format json >/tmp/like-rich-scored.json
	./scripts/build_report_from_cards.py examples/sample_company_cards.json --title "Sample Like Rich Report" --output /tmp/like-rich-sample-report.md
	./scripts/validate_sources.py examples/sample_company_cards.json
	python3 -c 'from pathlib import Path; import re; text=Path("SKILL.md").read_text(); m=re.match(r"^---\n(.*?)\n---", text, re.S); assert m and "name: like-rich" in m.group(1) and "description:" in m.group(1)'

sample-report:
	./scripts/build_report_from_cards.py examples/sample_company_cards.json --title "Sample Like Rich Report"

secret-scan:
	@if command -v gitleaks >/dev/null 2>&1; then \
		gitleaks detect --source . --config .gitleaks.toml --no-git --redact; \
	else \
		echo "gitleaks not installed; skipping"; \
	fi
