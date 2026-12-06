import { NavLink } from 'react-router'

export default function Navigation() {
  return (
    <nav className="nav nav-pills flex-wrap gap-1 pb-3" aria-label="Разделы приложения">
      <NavLink className="nav-link" to="/" end>Проверка</NavLink>
      <NavLink className="nav-link" to="/history">История</NavLink>
      <NavLink className="nav-link" to="/login">Вход</NavLink>
    </nav>
  )
}
