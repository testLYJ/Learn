const fs = require('fs');

console.log('开始读取文件');
function aa(){
    fs.readFile('example.txt', 'utf8', (err, data) => {  // 异步读取文件
    if (err) {
        console.error('读取文件失败：', err);
    } else {
        console.log('文件内容：', data.toString());
    }
});
}
aa()
console.log('文件读取操作已发起，继续执行其他代码');



// fs.readFile('file1.txt', 'utf8', (err, data1) => {
//     if (err) {
//         console.error('Error reading file1:', err);
//         return;
//     }

//     fs.readFile(data1, 'utf8', (err, data2) => {
//         if (err) {
//             console.error('Error reading file2:', err);
//             return;
//         }

//         fs.readFile(data2, 'utf8', (err, data3) => {
//             if (err) {
//                 console.error('Error reading file3:', err);
//                 return;
//             }

//             console.log('Data from all files:', data1, data2, data3);
//         });
//     });
// });
