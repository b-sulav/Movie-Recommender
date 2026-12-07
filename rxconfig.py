import reflex as rx

config = rx.Config(
    app_name="Movie_Recommender",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
    vite_allowed_hosts=["movie-recommender-9z43.onrender.com"],
    entrypoint = "Movie_Recommender.Movie_Recommender:app",
)