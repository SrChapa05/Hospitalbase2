document.addEventListener("DOMContentLoaded", function () {
  const chartDom = document.getElementById('grafico_estadisticas');
  const myChart = echarts.init(chartDom);

  const option = {
    title: {
      text: 'Estadísticas Hospitalarias',
      left: 'center',
      textStyle: { color: '#ccc' }
    },
    tooltip: {},
    legend: {
      data: ['Hijos nacidos', 'Madres atendidas'],
      top: 30,
      textStyle: { color: '#ccc' }
    },
    xAxis: {
      type: 'category',
      data: ['Semana', 'Mes', 'Año'],
      axisLabel: { color: '#ccc' }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: '#ccc' }
    },
    series: [
      {
        name: 'Hijos nacidos',
        type: 'bar',
        data: [
          parseInt(document.getElementById('hijos_semana').textContent),
          parseInt(document.getElementById('hijos_mes').textContent),
          parseInt(document.getElementById('hijos_ano').textContent)
        ]
      },
      {
        name: 'Madres atendidas',
        type: 'bar',
        data: [
          parseInt(document.getElementById('madres_semana').textContent),
          parseInt(document.getElementById('madres_mes').textContent),
          parseInt(document.getElementById('madres_ano').textContent)
        ]
      }
    ]
  };

  myChart.setOption(option);
});
