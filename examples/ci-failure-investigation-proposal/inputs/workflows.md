# Selected workflow lines

Line numbers added. The two CI definitions are byte-identical. The website and deployment definitions changed, as did tests/test_website_workflows.py.

[ci at c71bc4a](https://github.com/tugrulguner/skillpot/blob/c71bc4a201622bcd90e8632b2a6653003725004e/.github/workflows/ci.yml)

```text
20:         python-version: ['3.11', '3.12', '3.13', '3.14']
37:     uses: ./.github/workflows/website.yml
39:     if: ${{ always() }}
40:     needs: [checks, browser]
46:           CHECKS_RESULT: ${{ needs.checks.result }}
47:           BROWSER_RESULT: ${{ needs.browser.result }}
48:         run: test "$CHECKS_RESULT" = success && test "$BROWSER_RESULT" = success
```

[website at c71bc4a](https://github.com/tugrulguner/skillpot/blob/c71bc4a201622bcd90e8632b2a6653003725004e/.github/workflows/website.yml)

```text
12:     runs-on: ubuntu-latest
23:           node-version: '22.23.4'
26:       - run: npm ci
27:       - run: npm run build
28:       - run: node node_modules/@playwright/test/cli.js install --with-deps chromium
29:       - run: npm run test:browser
```

[website at 27ab3af](https://github.com/tugrulguner/skillpot/blob/27ab3af9489887f37088cb9dd591821b2cba05df/.github/workflows/website.yml)

```text
12:     runs-on: ubuntu-latest
16:       image: mcr.microsoft.com/playwright:v1.64.1-noble@sha256:2f05f8a734509a7b3f26a912639488ee08f58a7b292d14d62271bcff9038768f
27:           node-version: '22.23.4'
30:       - run: npm ci
31:       - run: npm run build
32:       - run: npm run test:browser
```

[deploy-website at 27ab3af](https://github.com/tugrulguner/skillpot/blob/27ab3af9489887f37088cb9dd591821b2cba05df/.github/workflows/deploy-website.yml)

```text
19:       image: mcr.microsoft.com/playwright:v1.64.1-noble@sha256:2f05f8a734509a7b3f26a912639488ee08f58a7b292d14d62271bcff9038768f
36:       - name: Check canonical repository sources
39:           "$RUNNER_TEMP/skillpot-source/bin/pip" install -r requirements-dev.txt
43:       - run: npm ci
45:       - run: npm run build
47:       - run: npm run test:browser
49:       - name: Deploy the verified static artifact
58:       - name: Verify public content after DNS and TLS propagation
```
