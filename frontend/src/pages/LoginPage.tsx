import Button from 'react-bootstrap/Button'
import Form from 'react-bootstrap/Form'

export default function LoginPage() {
  return (
    <>
      <h1 className="h3">Вход</h1>
      <p className="text-body-secondary">Демонстрационная форма. Вход появится в лабораторной № 4.</p>
      <Form style={{ maxWidth: 360 }}>
        <Form.Group className="mb-3" controlId="username">
          <Form.Label>Логин</Form.Label>
          <Form.Control autoComplete="username" disabled />
        </Form.Group>
        <Form.Group className="mb-3" controlId="password">
          <Form.Label>Пароль</Form.Label>
          <Form.Control type="password" autoComplete="current-password" disabled />
        </Form.Group>
        <Button type="submit" disabled>Войти</Button>
      </Form>
    </>
  )
}
