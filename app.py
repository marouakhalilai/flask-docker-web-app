
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>My Creative Space</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', sans-serif;
            background: #f8f7ff;
            color: #25233a;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 25px 8%;
            background: white;
        }

        .logo {
            font-size: 25px;
            font-weight: bold;
            color: #7554d9;
        }

        nav a {
            text-decoration: none;
            color: #555;
            margin-left: 25px;
        }

        .hero {
            min-height: 520px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 40px;
            padding: 65px 8%;
        }

        .content {
            max-width: 520px;
        }

        .content h1 {
            font-size: clamp(38px, 5vw, 58px);
            line-height: 1.15;
            margin-bottom: 20px;
        }

        .content h1 span {
            color: #7554d9;
        }

        .content p {
            color: #777;
            font-size: 18px;
            line-height: 1.8;
            margin-bottom: 30px;
        }

        .btn {
            display: inline-block;
            background: #7554d9;
            color: white;
            padding: 15px 28px;
            border-radius: 30px;
            text-decoration: none;
            transition: 0.3s;
        }

        .btn:hover {
            background: #5635b5;
            transform: translateY(-3px);
        }

        .hero img {
            width: 45%;
            max-width: 480px;
            height: 360px;
            object-fit: cover;
            border-radius: 25px;
            box-shadow: 0 15px 40px #00000020;
        }

        .about {
            text-align: center;
            padding: 65px 8%;
            background: white;
        }

        .about h2 {
            color: #7554d9;
            font-size: 32px;
            margin-bottom: 20px;
        }

        .about p {
            max-width: 650px;
            margin: auto;
            color: #777;
            line-height: 1.8;
        }

        footer {
            background: #25233a;
            color: white;
            text-align: center;
            padding: 25px;
        }

        @media (max-width: 700px) {
            nav {
                padding: 20px 5%;
            }

            nav a {
                margin-left: 10px;
            }

            .hero {
                flex-direction: column;
                padding: 45px 7%;
            }

            .hero img {
                width: 100%;
                height: 280px;
            }
        }
    </style>
</head>

<body>

    <nav>
        <div class="logo">MySpace.</div>
        <div>
            <a href="#home">Accueil</a>
            <a href="#about">À propos</a>
        </div>
    </nav>

    <section class="hero" id="home">

        <div class="content">
            <h1>
                Welcome to my
                <span>Creative World.</span>
            </h1>

            <p>
                Discover a space full of creativity,
                inspiration and beautiful moments.
                Every idea is the beginning of something amazing!
            </p>

            <a href="#about" class="btn">
                Discover More →
            </a>
        </div>

        <img src="/static/photo.jpg" alt="Beautiful landscape">

    </section>

    <section class="about" id="about">
        <h2>About This Project</h2>

        <p>
            This website was created using Python, Flask,
            HTML and CSS, then deployed using Docker and Nginx-inspired
            container technology.
            Welcome to my first Docker web project!
        </p>
    </section>

    <footer>
        © 2026 MySpace. Created with ❤️ and Docker.
    </footer>

</body>
</html>
    """)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
