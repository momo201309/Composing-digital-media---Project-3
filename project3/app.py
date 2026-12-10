from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "engcmp0610_secret_key"  # Required for Bootstrap flash alerts

# Portfolio items (Update these with your actual ENGCMP 0610 or Biology/Ecology projects!)
PORTFOLIO_ITEMS = [
    {
        "title": "PJAS Science Fair Research Project",
        "category": "Scientific Research",
        "description": "Independent scientific investigation presented at the Pennsylvania Junior Academy of Science (PJAS), earning 1st Place at Region 7 and 2nd Place at the State competition.",
        "role": "Lead Researcher & Presenter — designed the experimental methodology, collected and analyzed data, and delivered formal oral presentations to judging panels.",
        "skills": ["Experimental Design", "Data Analysis", "Public Speaking", "Scientific Writing"],
        "details": "Competed against regional and state finalists, defending methodology and findings during live Q&A sessions."
    },
    {
        "title": "Digital Media Composition: Visual & Audio Essay",
        "category": "ENGCMP 0610",
        "description": "A multimedia project created for Composing Digital Media exploring themes in ecology and human-environment interaction.",
        "role": "Creator & Editor — scripted the narrative, captured original media assets, and edited the final composition.",
        "skills": ["Digital Storytelling", "Media Editing", "Audience Analysis", "Creative Composition"],
        "details": "Built using principles of multimodal rhetoric, pacing, and visual hierarchy covered in class."
    },
    {
        "title": "Personal Portfolio Web Application",
        "category": "Web Development",
        "description": "A responsive multi-page personal portfolio web application built from scratch to showcase academic background, work experience, and creative projects.",
        "role": "Full-Stack Developer — engineered the Python/Flask routing and structured the front-end interface using HTML, CSS, JavaScript, and Bootstrap.",
        "skills": ["Python & Flask", "HTML5 & CSS3", "Bootstrap 5", "Git & GitHub"],
        "details": "Designed with modular Jinja2 templates and mobile-first responsive components."
    }
]

@app.route("/", methods=["GET", "POST"])
def about():
    if request.method == "POST":
        sender_name = request.form.get("name")
        flash(f"Thank you, {sender_name}! Your message has been received.", "success")
        return redirect(url_for("about"))
    return render_template("about.html", active_page="about")

@app.route("/resume")
def resume():
    return render_template("resume.html", active_page="resume")

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html", active_page="portfolio", projects=PORTFOLIO_ITEMS)

if __name__ == "__main__":

    
    app.run(debug=True)
