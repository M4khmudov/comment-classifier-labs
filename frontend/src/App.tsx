import Container from 'react-bootstrap/Container'
import { Navigate, Route, Routes } from 'react-router'
import Navigation from './components/Navigation'
import ClassifyPage from './pages/ClassifyPage'
import HistoryPage from './pages/HistoryPage'
import LoginPage from './pages/LoginPage'

export default function App() {
  return (
    <Container className="py-4" style={{ maxWidth: 720 }}>
      <header className="border-bottom mb-4">
        <p className="fs-5 fw-semibold mb-2">Классификатор комментариев</p>
        <Navigation />
      </header>
      <main>
        <Routes>
          <Route path="/" element={<ClassifyPage />} />
          <Route path="/history" element={<HistoryPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </Container>
  )
}
