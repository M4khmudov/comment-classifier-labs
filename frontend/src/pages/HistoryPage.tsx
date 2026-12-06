import Badge from 'react-bootstrap/Badge'
import Table from 'react-bootstrap/Table'
import { demoReviews } from '../demo'

export default function HistoryPage() {
  return (
    <>
      <h1 className="h3">История проверок</h1>
      <p className="text-body-secondary">Пример сохранённых комментариев.</p>
      <Table responsive bordered>
        <thead>
          <tr>
            <th scope="col">Комментарий</th>
            <th scope="col">Результат</th>
          </tr>
        </thead>
        <tbody>
          {demoReviews.map((review) => (
            <tr key={review.id}>
              <td>{review.text}</td>
              <td>
                {review.sentiment === 'positive'
                  ? <Badge bg="success">Положительный</Badge>
                  : <Badge bg="danger">Отрицательный</Badge>}
              </td>
            </tr>
          ))}
        </tbody>
      </Table>
    </>
  )
}
