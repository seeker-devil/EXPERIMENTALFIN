import Product from "./Product.js";
import Cart from "./Cart.js";
import { renderProducts, renderCart } from "./ui.js";

const products = [
  new Product({
    id: "ch1",
    name: "Chocolate 70% Cacao",
    category: "Chocolate",
    price: 4.50,
    img: "assets/img/choco1.jpg",
    desc: "Intenso, notas tostadas y final elegante."
  }),
  new Product({
    id: "ch2",
    name: "Trufas Artesanales",
    category: "Chocolate",
    price: 6.25,
    img: "assets/img/choco1.jpg",
    desc: "Cremosas y delicadas, perfectas para regalo."
  }),
  new Product({
    id: "v1",
    name: "Vino Tinto Reserva",
    category: "Vino",
    price: 12.90,
    img: "assets/img/wine1.jpg",
    desc: "Cuerpo medio, ideal para maridar con cacao."
  }),
];

const cart = new Cart();

// Elements
const gridEl = document.getElementById("productGrid");
const cartItemsEl = document.getElementById("cartItems");
const cartCountEl = document.getElementById("cartCount");
const cartTotalEl = document.getElementById("cartTotal");
const btnVaciar = document.getElementById("btnVaciar");

function onAdd(productId) {
  const p = products.find(x => x.id === productId);
  if (!p) return;
  cart.add(p);
  renderCart(cart, cartItemsEl, cartCountEl, cartTotalEl);
}

// Initial render
renderProducts(products, gridEl, onAdd);
renderCart(cart, cartItemsEl, cartCountEl, cartTotalEl);

// Events
btnVaciar.addEventListener("click", () => {
  cart.clear();
  renderCart(cart, cartItemsEl, cartCountEl, cartTotalEl);
});
