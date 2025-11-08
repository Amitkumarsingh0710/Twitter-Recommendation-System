import React from 'react'
import { NavLink } from 'react-router-dom'
import { useNavigate } from 'react-router-dom';

const Navbar = () => {
  const navigate = useNavigate();

  const handleLogout = async () => {
    try {
      const res = await fetch('http://localhost:5000/logout', {
        method: 'POST',
        credentials: 'include', // Send cookies
      });

      const result = await res.json();

      if (res.ok) {
        alert(result.message || 'Logged out successfully');
        navigate('/login');
      } else {
        alert(result.error || 'Logout failed');
      }
    } catch (error) {
      alert('An error occurred during logout');
    }
  };

    return (
        <div>
            <nav className="bg-indigo-500 text-white p-4">
                <div className="container w-full mx-auto flex justify-between items-center">
                    <div className="text-2xl font-bold">RECOMMENDATION SYSTEM</div>
                    <ul className="flex space-x-6">
                        <NavLink
                            to="/"
                            className={({ isActive }) => isActive ? "underline text-black-600 hover:text-2xl" :"text-black"}
                        >
                            Home
                        </NavLink>
                        <NavLink
                            to="/about"
                            className={({ isActive }) => isActive ?  "underline text-black-600 hover:text-2xl" : "text-black"}
                        >
                            About
                        </NavLink>
                        <NavLink
                            to="/signup"
                            className={({ isActive }) => isActive ? "underline text-black-600 hover:text-2xl" : "text-black"}
                        >
                            Signup
                        </NavLink>
                        <NavLink
                            to="/login"
                            className={({ isActive }) => isActive ?  "underline text-black-600 hover:text-2xl" : "text-black"}>
                            Login-in
                        </NavLink>
                        <NavLink
                            to="/logout"
                             onClick={handleLogout}
                            className={({ isActive }) => isActive ?  "underline text-black-600 hover:text-2xl" : "text-black"}>
                            Logout
                        </NavLink>
                        {/* <NavLink
                            to="/reports"
                            className={({ isActive }) => isActive ? "underline text-black-600 hover:text-2xl" : "text-black"}>
                            Reports
                        </NavLink> */}
                        {/* <NavLink
                            to="/contact"
                            className={({ isActive }) => isActive ? "underline text-blue-600" : ""}>
                            contacts
                        </NavLink> */}

                    </ul>
                </div>
            </nav>
        </div>
    )
}

export default Navbar

