
/** @type {import('tailwindcss').Config} */
module.exports = {
    content: [
        "./templates/**/*.html",
        "./apps/**/*.html",
        "./apps/**/*.py",
    ],
    theme: {
        extend: {
            colors: {
                kmv: {
                    navy: "#1B365D",
                    gold: "#C5A059",
                },
            },
        },
    },
    plugins: [],
};
