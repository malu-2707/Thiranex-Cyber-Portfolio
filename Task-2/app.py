
from flask import Flask, render_template, request
from vulnerability_scanner import (
    validate_target,
    run_nmap,
    check_http,
    assess_findings
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    error = None

    if request.method == "POST":
        target_input = request.form.get("target", "").strip()

        try:
            target, ip = validate_target(target_input)

            ports = run_nmap(target)

            web_results = []

            for item in ports:
                if item["port"] in (80, 443, 8080, 8443):
                    scheme = (
                        "https"
                        if item["port"] in (443, 8443)
                        else "http"
                    )

                    web_results.append(
                        check_http(target, item["port"], scheme)
                    )

            findings = assess_findings(ports, web_results)

            results = {
                "target": target,
                "ip": ip,
                "ports": ports,
                "web_results": web_results,
                "findings": findings
            }

        except Exception as exc:
            error = str(exc)

    return render_template(
        "index.html",
        results=results,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
