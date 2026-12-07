
fn main() {
    println!("Hola, mundo");
}

fn main() {
    let mut x = 5;
    x = 6;
    println!("{}", x);
}

fn main() {
    println!("{}", 7 / 2);
    println!("{}", 7.0 / 2.0);
}

fn main() {
    let edad = 17;

    if edad >= 18 {
        println!("Mayor de edad");
    } else {
        println!("Menor de edad");
    }
}

fn main() {
    for i in 1..4 {
        println!("Vuelta {}", i);
    }
}

fn main() {
    let mut contador = 3;

    while contador > 0 {
        println!("Cuenta: {}", contador);
        contador = contador - 1;
    }

    println!("¡Despegue!");
}

fn main() {
    let alumnos = ["Ana", "Luis", "Marta"];

    for alumno in alumnos {
        println!("{}", alumno);
    }
}

fn saludar(nombre: &str) {
    println!("Hola, {}", nombre);
}

fn main() {
    saludar("Ana");
    saludar("Luis");
}



