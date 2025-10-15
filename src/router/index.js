import {createRouter, createWebHistory} from "vue-router";
import Home from "../views/Home.vue";
import Control from "../views/Control.vue";
import Blog from "../views/Blog.vue";
import Solicitud from "../views/Solicitud.vue";

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'home',
            component: Home
        },
        {
            path: '/Control',
            name: 'Control',
            component: Control
        },
        {
            path: '/Blog',
            name: 'Blog',
            component: Blog
        },
        {
            path: "/Solicitud",
            name: "Solicitud",
            component: Solicitud
        }
    ]
})

export default router;