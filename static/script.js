
const button = document.getElementById('run_button');
const result = document.getElementById('result');
let x_chart = null;
let error_chart = null;

function input(_input, _value) {

    _input.addEventListener('input', () => {
        _value.textContent = _input.value;
    });

}

const m_input = document.getElementById('m_slider');
const m_value = document.getElementById('m_value');

input(m_input, m_value);

const c_input = document.getElementById('c_slider');
const c_value = document.getElementById('c_value');

input(c_input, c_value);

const k_input = document.getElementById('k_slider');
const k_value = document.getElementById('k_value');

input(k_input, k_value);

const x0_input = document.getElementById('x0_slider');
const x0_value = document.getElementById('x0_value');

input(x0_input, x0_value);

const v0_input = document.getElementById('v0_slider');
const v0_value = document.getElementById('v0_value');

input(v0_input, v0_value);

const dt_select = document.getElementById('dt_input');

async function springmassdampa() {
    const box = document.getElementById('chart_box');
    try {
        button.disabled=true;

        result.textContent = '計算中...';
        const query=`?m=${m_input.value}&c=${c_input.value}&k=${k_input.value}&x0=${x0_input.value}&v0=${v0_input.value}&dt=${dt_select.value}`
    const response = await fetch(`/api/simulate${query}`);
        const box = document.getElementById('chart_box');
        if (!response.ok) {
            if (x_chart) {
                x_chart.destroy();
                x_chart = null;
            }

            error_chart.destroy()
            box.classList.add('hidden');
            result.textContent = '入力値が範囲外です。条件を確認してください';
        } else {
            box.classList.remove('hidden');

            const data = await response.json();
            console.log(data);

            const methods = [
                { name: 'Euler', info: data.euler },
                { name: 'Heun', info: data.heun },
                { name: 'SciPy', info: data.scipy },
                { name: 'Rk4',info: data.rk4}
            ];

            const allerrors = methods
                .map(m => `${m.name}:${m.info.max_error.toFixed(4)}`)
                .join('/');

            const warnedName = methods.filter(m => m.info.warning)
                .map(m => m.name);

            const status_text = warnedName.length > 0
                ? `許容以上の誤差があります(${warnedName.join(', ')})`
                : '誤差は許容内です';

            result.textContent = `${status_text}:${allerrors}`;

            const x_canvas = document.getElementById('chart_position');
            const time_map = data.t.map(p => p.toFixed(2))

            if (x_chart) {
                x_chart.destroy()
            };

            x_chart = new Chart(x_canvas, {
                type: 'line',
                data: {
                    labels: time_map,
                    datasets: [
                        {
                            label: 'euler_method',
                            data: data.euler.x,
                            pointRadius: 0,
                            borderWidth: 2
                        },
                        {
                            label: 'heun_method',
                            data: data.heun.x,
                            pointRadius: 0,
                            borderWidth: 2
                        },
                        {
                            label: 'exact_solution',
                            data: data.exact.x,
                            pointRadius: 0,
                            borderWidth: 2,
                            borderDash: [6, 4]
                        },
                        {
                            label: 'scipy_method',
                            data: data.scipy.x,
                            pointRadius: 0,
                            borderWidth: 2
                        },
                        {
                            label: 'rk4_method',
                            data: data.rk4.x,
                            pointRadius: 0,
                            borderWidth: 2
                        }
                    ]

                },
                options: {
                    plugins: {
                        title: {
                            display: true,
                            text: '時間変化とxの変位'
                        }
                    }
                }
            }
            );

            const error_canvas = document.getElementById('error_chart');

            if (error_chart) {
                error_chart.destroy()
            };
            error_chart = new Chart(error_canvas, {
                type: 'line',
                data: {
                    labels: time_map,
                    datasets: [
                        {
                            label: 'euler_method',
                            data: data.euler.error,
                            pointRadius: 0,
                            borderWidth: 2
                        },
                        {
                            label: 'heun_method',
                            data: data.heun.error,
                            pointRadius: 0,
                            borderWidth: 2
                        },
                        {
                            label: 'scipy_method',
                            data: data.scipy.error,
                            pointRadius: 0,
                            borderWidth: 2
                        },
                        {
                            label: 'rk4_method',
                            data: data.rk4.error,
                            pointRadius: 0,
                            borderWidth: 2
                        }
                    ]
                },
                options: {
                    plugins: {
                        title: {
                            display: true,
                            text: '各メソッドの誤差'
                        }
                    }
                }
            });

            
            const csv_downloader=document.getElementById('csv_link');
            csv_downloader.href=`/api/simulate.csv${query}`;
        }
    } catch (error) {
        //aaa
        console.error(error);
        result.textContent = '通信失敗しました。サーバーの状況を確認してください';

    } finally {
         button.disabled = false;
    }
}


button.addEventListener("click", springmassdampa);





