import React, {useState} from 'react'
fd.append('mode', mode)
fd.append('template', template)
try{
const res = await axios.post(process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000/personalize', fd, {
headers: {'Content-Type':'multipart/form-data'},
responseType: 'blob'
})
const url = window.URL.createObjectURL(new Blob([res.data], {type:'image/png'}))
setResultUrl(url)
}catch(err){
console.error(err)
alert('Server error: '+(err?.response?.data?.message || err.message))
}finally{ setLoading(false) }



return (
<form onSubmit={handleSubmit} style={{display:'grid', gap:12}}>
<label>
Choose photo
<input type="file" accept="image/*" onChange={e=>setFile(e.target.files[0])} />
</label>
<label>
Mode
<select value={mode} onChange={e=>setMode(e.target.value)}>
<option value="local">Local cartoonify (no cloud)</option>
<option value="replicate">Replicate / SDXL + ControlNet (cloud)</option>
</select>
</label>
<label>
Template
<select value={template} onChange={e=>setTemplate(e.target.value)}>
<option value="template1">Template 1</option>
</select>
</label>
<button type="submit" disabled={loading}>{loading? 'Processing…':'Personalize'}</button>


{resultUrl && (
<div>
<h3>Result</h3>
<img src={resultUrl} style={{maxWidth:'100%'}} alt="personalized" />
<p><a href={resultUrl} download="personalized.png">Download PNG</a></p>
</div>
)}


</form>
)
