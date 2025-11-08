import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import { createBrowserRouter, RouterProvider } from 'react-router-dom'
import Navbar from './Components/Navbar'
import Layout from './Components/Layout'
import HomePage from './Components/HomePage'
import Footer from './Components/Footer'
import Login from './Components/Login'
import Signup from './Components/Signup'
import About from './Components/About'
import Reports from './Components/Reports'
import ProtectedRoute from './Components/ProtectedRoute';
function App() {
 let router = createBrowserRouter([
  {
    path:'/',
    element:(
      <ProtectedRoute>
          <div>
            <Layout/>
            <HomePage/>
           <Footer/>
        </div>,
      </ProtectedRoute>
    )
   
 },
 {
    path:'/about',
    element:
          <div>
            <Layout/>
            <About/>
           <Footer/>
        </div>,
 },
 {
   path:'/signup',
    element:
    <div>
      <Layout/>
      <Signup/>
      <Footer/>
    </div>,
 },
 {
   path:'/login',
    element:
    <div>
      <Layout/>
      <Login/>
      <Footer/>
    </div>,
 },
 {
  path: '/reports',
  element: (
    <ProtectedRoute>
      <div>
        <Layout />
        <Reports />
        <Footer />
      </div>
    </ProtectedRoute>
  )
}

]);
  return (
    <>
      <div>
        <RouterProvider router={router} />
      </div>

    </>
  )
}

export default App
