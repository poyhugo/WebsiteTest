# Clothes Store Website

Static storefront for a clothing brand with direct ordering through WhatsApp.

## Files

- `index.html`: main landing page
- `styles.css`: visual design and responsive layout
- `script.js`: product list and WhatsApp link generation

## Customize

1. Open `script.js`
2. Replace `526692253073` with your WhatsApp number in international format if needed
3. Update the product names, prices, descriptions, and sizes in the `products` array

## Run

Open `index.html` in a browser.

## GitHub Pages

This project is prepared to deploy the `clothes-store-website` folder directly to GitHub Pages with GitHub Actions.

1. Push this repository to GitHub
2. Make sure your default branch is `main`
3. In GitHub, open `Settings > Pages`
4. Under `Build and deployment`, select `GitHub Actions`
5. Push a change to the `clothes-store-website` folder, or run the workflow manually from the `Actions` tab

GitHub will publish the site and give you a public URL like:

`https://your-user-name.github.io/your-repository-name/`

The deployment workflow file is:

`/.github/workflows/deploy-clothes-store.yml`