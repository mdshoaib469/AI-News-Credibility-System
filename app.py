
from flask import Flask, render_template, request, redirect, url_for
from collections import Counter
from datetime import datetime, timedelta
from config import Config
from database import db, NewsAnalysis
from analyzer import analyze_news


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()


def render_dashboard(error=None, form_values=None, status=200):
    total_analyses = NewsAnalysis.query.count()
    recent_analyses = NewsAnalysis.query.order_by(
        NewsAnalysis.created_at.desc()
    ).limit(5).all()

    return render_template(
        "dashboard.html",
        total_analyses=total_analyses,
        recent_analyses=recent_analyses,
        error=error,
        form_values=form_values or {}
    ), status


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    article_url = request.form.get("article_url", "").strip()
    article_text = request.form.get("article_text", "").strip()
    article_title = request.form.get("article_title", "").strip()

    try:
        result = analyze_news(
            article_url=article_url,
            article_text=article_text,
            article_title=article_title
        )

        # Prepare a summary for the database
        statuses = [item["status"] for item in result["results"]]

        if statuses:
            summary = ", ".join(
                f"{status}: {statuses.count(status)}"
                for status in dict.fromkeys(statuses)
            )
        else:
            summary = "No factual claims identified."

        # Save analysis in SQLite
        record = NewsAnalysis(
            article_title=result["title"],
            article_url=result["url"] or None,
            article_content=result["content"],
            credibility_status=summary,
            credibility_score=None,
            explanation=(
                "This is an initial analysis. External evidence retrieval "
                "has not yet been connected."
            )
        )

        db.session.add(record)
        db.session.commit()

        result["analysis_id"] = record.id

        return render_template("result.html", result=result)

    except ValueError as error:
        if request.form.get("return_to") == "dashboard":
            return render_dashboard(
                error=str(error),
                form_values=request.form,
                status=400
            )
        return render_template("index.html", error=str(error))

    except Exception as error:
        db.session.rollback()
        app.logger.exception("News analysis failed")
        if request.form.get("return_to") == "dashboard":
            return render_dashboard(
                error=f"Analysis failed: {error}",
                form_values=request.form,
                status=500
            )
        return render_template(
            "index.html",
            error=f"Analysis failed: {error}"
        ), 500


@app.route("/dashboard")
def dashboard():

    all_analyses = NewsAnalysis.query.order_by(
        NewsAnalysis.created_at.desc()
    ).all()

    total_analyses = len(all_analyses)

    url_analyses = sum(
        1 for item in all_analyses if item.article_url
    )

    text_analyses = total_analyses - url_analyses

    recent_analyses = all_analyses[:5]

    # Count analysis statuses
    status_counts = Counter()

    for item in all_analyses:
        if item.credibility_status:
            parts = item.credibility_status.split(",")

            for part in parts:
                if ":" in part:
                    status, count = part.rsplit(":", 1)

                    try:
                        status_counts[status.strip()] += int(count.strip())
                    except ValueError:
                        pass

    # Count analyses from the last 7 days
    seven_days_ago = datetime.utcnow() - timedelta(days=7)

    daily_counts = {}

    for i in range(7):
        day = (seven_days_ago + timedelta(days=i)).date()
        daily_counts[day.strftime("%d %b")] = 0

    for item in all_analyses:
        if item.created_at:
            date_label = item.created_at.strftime("%d %b")

            if date_label in daily_counts:
                daily_counts[date_label] += 1

    return render_template(
        "dashboard.html",
        total_analyses=total_analyses,
        url_analyses=url_analyses,
        text_analyses=text_analyses,
        recent_analyses=recent_analyses,
        status_counts=dict(status_counts),
        daily_counts=daily_counts
    )
    return render_dashboard()


@app.route("/history")
def history():

    previous_analyses = NewsAnalysis.query.order_by(
        NewsAnalysis.created_at.desc()
    ).limit(100).all()

    return render_template(
        "history.html",
        previous_analyses=previous_analyses
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
