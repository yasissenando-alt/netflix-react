export default async function handler(req, res) {
  const query = req.query.q || 'Philippines';
  const API_KEY = process.env.NEWSDATA_API_KEY || 'pub_0318d0b2916048e0914e48838720b00c';
  
  try {
    const response = await fetch(
      `https://newsdata.io/api/1/latest?apikey=${API_KEY}&q=${encodeURIComponent(query)}&language=en`
    );
    const data = await response.json();
    res.status(200).json(data);
  } catch (error) {
    res.status(500).json({ status: 'error', message: error.message });
  }
}
