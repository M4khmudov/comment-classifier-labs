import { useState } from 'react'
import Alert from 'react-bootstrap/Alert'
import Button from 'react-bootstrap/Button'
import Form from 'react-bootstrap/Form'
import { demoReviews } from '../demo'

export default function ClassifyPage() {
  const [example, setExample] = useState(0)
  const review = demoReviews[example]
  const isPositive = review.sentiment === 'positive'

  return (
    <>
      <h1 className="h3">Проверка отзыва</h1>
      <Form.Group className="my-3" controlId="review">
        <Form.Label>Пример комментария</Form.Label>
        <Form.Control as="textarea" rows={3} value={review.text} readOnly />
      </Form.Group>
      <Alert variant={isPositive ? 'success' : 'danger'}>
        Результат: {isPositive ? 'положительный' : 'отрицательный'}
      </Alert>
      <Button variant="outline-primary" onClick={() => setExample(1 - example)}>
        Другой пример
      </Button>
    </>
  )
}
