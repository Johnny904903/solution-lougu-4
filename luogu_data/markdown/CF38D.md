# CF38D Vasya the Architect

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF38D

## 题目描述

给定 $n$ 个立方体，从 $1$ 到 $n$ 编号，宽度为 $w$ 的立方体的重量是 $w^3$。  

Vasya 想要设计一座塔。  

在他的设计中，对于 $\forall i \in [2,n]$，第 $i$ 个立方题将摆放在第 $i-1$ 个立方体的上面，保证第 $i$ 个立方体与第 $i-1$ 个立方体的接触面积大于 $0$。  

现在，你需要依次尝试将第 $1,2,\cdots,n$ 个立方体摆放到塔的上方，问最多摆放多少个塔之后，塔不会倒塌。    

本题的塔是否倒塌，判定方式和现实世界是一致的，本题符合静力学定律。  

将会在输入里面给你每个立方体的底部正方形的位置。

## 输入格式

第一行给定一个整数 $n$，表示立方体的数量。  

接下来 $n$ 行，每行给定 $4$ 个由空格隔开的整数 $x_1,y_1,x_2,y_2$，$(x_1,y_1)$ 和 $(x_2,y_2)$ 代表了一个立方体底部正方形的两个相对的角在平面直角坐标系中的位置（左上对右下，或者左下对右上）。

## 输出格式

一行一个整数，代表答案。

## 样例

### 样例输入 #1

```text
2
0 0 3 3
1 0 4 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2
0 0 3 3
2 0 5 3
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
3
0 0 3 3
1 0 4 3
2 0 5 3
```

### 样例输出 #3

```text
3
```

## 提示

$n \le 100$。  
$x_1 \neq x_2$。    
$|x_1-x_2| = |y_1-y_2|$。

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：CF38D Vasya the Architect

- 作者：ZMQ_Ink65536（UID 1125291）
- 发布时间：2024-10-04 16:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/50104nns

## 题解：CF38D Vasya the Architect

**物理公式题**。

### 解题思路

**暴力枚举**放第 $i$ 块方块时塔会不会倒。

如果放第 $i$ 块时这个塔的第 $1$ 到 $i$ 层，$2$ 到 $i$ 层 $\cdots\ i - 1$ 到 $i$ 层的质心都在支点上，则此时塔是稳定的。否则塔是不稳定的，输出 $i - 1$。如果整个塔直到所有方块放完还没有倒塌，输出 $n$。我们可以直接套用物理公式求解答案，复杂度 $O(n^3)$。

### 物理知识补充

一个物体是稳定的，当且仅当在它的任何点上，施加在该点上的力矩和为零。即，该物体的质心投影位于该物体所在的支点投影的内部或边界时，它才是稳定的。

若现在在检查放置第 $k$ 个方块，每个立方体的左上角为 $(x_{i , 1} , y_{i , 1})$，右下角的坐标为 $(x_{i , 2} , y_{i , 2})$，则这部分的质心投影坐标为，$(x_c , y_c)$，有：

$$x_c = \frac{\sum_{i}^{k}(|x_{i,1}-x_{i,2}|^3\times\frac{x_{i,1}+x_{i,2}}{2})}{\sum_{i}^{k}|x_{i,1}-x_{i,2}|^3},y_c=\frac{\sum_{i}^{k}(|y_{i,1}-y_{i,2}|^3\times\frac{y_{i,1}+y_{i,2}}{2})}{\sum_{i}^{k}|y_{i,1}-y_{i,2}|^3}$$

### 参考代码

```cpp
#include<bits/stdc++.h>
#pragma GCC optimize(2)
using namespace std;
int n , a[105] , b[105] , c[105] , xa , ya , xb , yb , w;
double u , v;
int main()
{
	ios::sync_with_stdio(0);
	ios_base::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for(int i = 1 ; i <= n ; i++)
	{
		cin >> xa >> ya >> xb >> yb;
		a[i] = xa + xb;
		b[i] = ya + yb;
		c[i] = abs(xb - xa);
		for(int j = 1 ; j <= i ; j++)
		{
			u = v = w = 0;
			for(int k = j + 1 ; k <= i ; k++)
			{
				int m = c[k] * c[k] * c[k];
				u += a[k] * m;
				v += b[k] * m;
				w += m;
			}
			u = u / w;
			v = v / w;
			if(max(fabs(u - a[j]) , fabs(v - b[j])) > c[j])
			{
				cout << i - 1;
				return 0;
			}
		}
	}
	cout << n;
	return 0;
}
```

[record](https://codeforces.com/contest/38/submission/284274177)。

---

### 题解 2：CF38D Vasya the Architect 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2023-01-23 17:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/waz0n0lk

## 前言

CF 远古物理题，没给出任何的提示，对于一些物理不好的同学不是很公平。而且官网上只有俄语题解。

## 解法

本题需要一些前置物理知识。

一个物体是稳定的，当且仅当在它的任何点上，施加在该点上的力矩和为零。即，该物体的质心投影位于该物体所在的支点投影的内部或边界时，它才是稳定的。

考虑原问题，每次添加一个立方体时，都要考虑它会不会使整个系统的稳定的状态被打破：只用判断整个“塔”中的所有“后缀”是否稳定即可。具体地，我们只要求出这个后缀的质心即可解决问题。

按照题目描述，设整个“后缀”的质心投影的坐标为 $(x_c,y_c)$，每一个立方体的投影的左上角、右下角的坐标为 $(x_{i,1},y_{i,1}),(x_{i,2},y_{i,2})$，我们有：

设 $x_i=\dfrac{x_{i,1}+x_{i,2}}{2},y_i=\dfrac{y_{i,1}+y_{i,2}}{2},$

$m_i=|x_{i,1}-x_{i,2}|^3=|y_{i,1}-y_{i,2}|^3,$

有 $x_c=\dfrac{\sum\limits_im_ix_i}{\sum\limits_im_i},y_c=\dfrac{\sum\limits_im_iy_i}{\sum\limits_im_i}$。

直接套用上面的公式循环求解即可。

放代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int main(){
  ios::sync_with_stdio(false);
  int n; cin>>n;
  vector<int> a(n),b(n),c(n);
  for(int i=0;i<n;i++){
    int x1,y_,x2,y2; cin>>x1>>y_>>x2>>y2;
    // 这里不用 y1 的原因是会与 cmath 库里面的 y1 函数发生命名冲突，导致 CE
    a[i]=x1+x2,b[i]=y_+y2,c[i]=abs(x2-x1); // c[i] 的立方即为 m[i]
    for(int j=0;j<i;j++){
      double u=0,v=0; int w=0;
      for(int k=j+1;k<=i;k++){
        int m=c[k]*c[k]*c[k];
        u+=a[k]*m,v+=b[k]*m,w+=m; // 套公式
      }
      u=u/w,v=v/w; // 套公式，两个和相除
      if(max(fabs(u-a[j]),fabs(v-b[j]))>c[j]+1e-8){
        cout<<i<<endl; return 0;
      } // 判断质心的投影是否在规定区域内，加上 1e-8 是为了避免精度误差
    }
  }
  cout<<n<<endl; // 能垒完所有的立方体
  return 0;
}
```

---

