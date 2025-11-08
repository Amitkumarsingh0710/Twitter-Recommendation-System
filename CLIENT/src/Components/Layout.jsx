import React from 'react'
import Navbar from './Navbar'
import { Outlet } from "react-router-dom";
 // Assuming Outlets is a component that handles routing or nested routes
const Layout = () => {
  return (
    <div>
       <Navbar/>   
       <Outlet/> 
    </div>
  )
}

export default Layout
