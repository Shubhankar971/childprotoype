import React from 'react'
import Upload from '../components/Upload'


export default function Home() {
return (
<main style={{maxWidth:900, margin:'24px auto', fontFamily:'system-ui'}}>
<h1>Child Photo Personalizer — Prototype</h1>
<p>Upload a child's photo and get a stylized illustration composited into the chosen template.</p>
<Upload />
</main>
)
}