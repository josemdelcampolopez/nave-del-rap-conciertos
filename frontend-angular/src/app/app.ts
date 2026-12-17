import { Component, inject, isDevMode, signal } from '@angular/core';
import { Router, RouterOutlet } from '@angular/router';

@Component({
  imports: [RouterOutlet],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  urlAdmin = isDevMode() ? 'http://127.0.0.1:5000/admin' : '/admin';
  // Navegar directamente al componente conciertos
  router:Router = inject(Router)

  ngOnInit(){
    this.router.navigate(["conciertos"])
  }

}
