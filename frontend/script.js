let token = ""

async function register(){
 await fetch("http://localhost:8000/register",{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({email:email.value,password:password.value})
 })
 alert("Registered")
}

async function login(){
 let res = await fetch("http://localhost:8000/login",{
  method:"POST",
  headers:{"Content-Type":"application/json"},
  body:JSON.stringify({email:email.value,password:password.value})
 })
 let data = await res.json()
 token = data.access_token
 loadTasks()
}

async function createTask(){
 await fetch("http://localhost:8000/tasks",{
  method:"POST",
  headers:{Authorization:`Bearer ${token}`,"Content-Type":"application/json"},
  body:JSON.stringify({title:taskTitle.value})
 })
 loadTasks()
}

async function loadTasks(){
 let res = await fetch("http://localhost:8000/tasks",{
  headers:{Authorization:`Bearer ${token}`}
 })
 let tasks = await res.json()
 tasksList.innerHTML=""
 tasks.forEach(t=>{
   tasksList.innerHTML += `<li>${t.title}</li>`
 })
}