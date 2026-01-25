import { initializeApp } from "https://www.gstatic.com/firebasejs/9.6.1/firebase-app.js";
import { getDatabase, ref, push, onChildAdded, onChildChanged, update, onValue, get, child } from "https://www.gstatic.com/firebasejs/9.6.1/firebase-database.js";

const firebaseConfig = {
  apiKey: "AIzaSyCX47Y3sINJSt8Q7jxiF6p_D3NtZnIhKg4",
  authDomain: "precare-97d6f.firebaseapp.com",
  projectId: "precare-97d6f",
  storageBucket: "precare-97d6f.firebasestorage.app",
  messagingSenderId: "348109160751",
  appId: "1:348109160751:web:a35e0485551e4aed77e1da",
  measurementId: "G-LBTM6FLLEB"
};

const app = initializeApp(firebaseConfig);
const db = getDatabase(app);

// NOTICE: 'onChildChanged' is now included in this list!
export { db, ref, push, onChildAdded, onChildChanged, update, onValue, get, child };