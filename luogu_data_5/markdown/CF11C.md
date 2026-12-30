# CF11C How Many Squares?

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：64000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF11C

## 题目描述

你有一个 $0 1$ 矩阵。里面有多少个正方形？其中正方形的边用 $1$ 表示。我们现在只对这些正方形感兴趣：

第一种：每条边与矩阵的边平行的正方形；

第二种：每条边与矩阵的对角线平行的正方形。

例如下面的正方形有且只有一个正方形（第一种）：

```plain
0000000
0111100 
0100100
0100100 
0111100
```

下面的正方形有且只有一个正方形（第二种）：

```plain
0000000
0010000
0101000
0010000
0000000
```

一个正方形必须包含一个 $1$ 而且边和角不能接触别的 $1$ 。当然，这是一个正方形，每条边的长度应该相等。

矩阵里有多少个正方形？

## 输入格式

第一行是一个整数 $t$（$1 \le t \le 10000$），表示这个测试点测试数据的组数。接下来是每组测试数据。每组测试数据的第一行有两个整数 $n, m$（$2 \le n, m \le 250$），$n$ 是行数 $m$ 是列数。接下来 $n$ 行每行 $m$ 个字符（`0` 或 `1`）。

每组测试数据字符总数不超过 $10^{6}$。

对任何测试点都适用。

## 输出格式

输出正好 $t$ 行，对应每组测试数据的答案。

----

感谢@rose_ 提供的翻译

## 样例

### 样例输入 #1

```text
2
8 8
00010001
00101000
01000100
10000010
01000100
00101000
11010011
11000011
10 10
1111111000
1000001000
1011001000
1011001010
1000001101
1001001010
1010101000
1001001000
1000001000
1111111000
```

### 样例输出 #1

```text
1
2
```

### 样例输入 #2

```text
1
12 11
11111111111
10000000001
10111111101
10100000101
10101100101
10101100101
10100000101
10100000101
10111111101
10000000001
11111111111
00000000000
```

### 样例输出 #2

```text
3
```

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：CF11C How Many Squares? 题解

- 作者：TsH_GD（UID 559502）
- 发布时间：2021-11-22 20:38
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/0hvucu67

## 题意分析

这道题基本像是巧法锻炼思维。

首先 我们 **枚举正方形的左上角坐标 然后依次扫描四条边的长度** 。 

**注意这里扫描有两种方式 平行于边以及平行于对角线**。

**判断四条边的长度是否相等 这是第一个指标** 。
 
 
然后，我们还需要 **判断这是否是一个独立的正方形** 。

这里 我们可以 **使用搜索判断联通 $ 1 $ 的个数** 。

然后看看这 **数量是否和正方形的 $ 1 $ 的数量相等** 这是第二个指标。




## 代码思路

对于当前点,先找以它为顶点第一类正方形边长,再找第二类正方形边长。

最后计算一下以它为顶点的连通块 $ 1 $ 的数目。

如果 $ 1 $ 的个数等于边长减 $ 1 $ 乘 $ 4 $ 。

那么这就是一类正方形。


```cpp
#include <iostream>
#include <cstring>
#include <cstdio>
using namespace std;
const int N = 255;
int n,m;
int xx[8] = {-1,1,0,0,-1,-1,1,1};
int yy[8] = {0,0,-1,1,-1,1,-1,1};
char s[N][N];
int dfs_1(int x,int y) {
	int a = 1,b = 1,c = 1,d = 1;
	while(x+1<=n&&s[x+1][y]=='1') x++,a++;
	while(y+1<=m&&s[x][y+1]=='1') y++,b++;
	while(x-1>0&&s[x-1][y]=='1') x--,c++;
	while(y-1>0&&s[x][y-1]=='1') y--,d++;
	if(a==b&&c==d&&a==c) return a;
	return 0;
}
int dfs_2(int x,int y) {
	int a = 1,b = 1,c = 1,d = 1;
	while(x+1<=n&&y-1>0&&s[x+1][y-1]=='1') x++,y--,a++;
	while(x+1<=n&&y+1<=m&&s[x+1][y+1]=='1') x++,y++,b++;
	while(x-1>0&&y+1<=m&&s[x-1][y+1]=='1') x--,y++,c++;
	while(x-1>0&&y-1>0&&s[x-1][y-1]=='1') x--,y--,d++;
	if(a==b&&b==c&&c==d) return a;
	return 0;
}
int dfs_3(int x,int y) {
	s[x][y] = '0';
	int w = 1;
	for(int i=0; i<8; i++) {
		int dx = x+xx[i],dy = y+yy[i];
		if(dx>0&&dx<=n&&dy>0&&dy<=m&&s[dx][dy]=='1')
			w+=dfs_3(dx,dy);
	}
	return w;
}
int main() {
	int T;
	scanf("%d",&T);
	while(T--) {
		int ans = 0;
		scanf("%d%d",&n,&m);
		for(int i=1; i<=n; i++) scanf("%s",s[i]+1);
		for(int i=1; i<=n; i++)
			for(int j=1; j<=m; j++)
				if(s[i][j]=='1') {
					int a = dfs_1(i,j);
					int b = dfs_2(i,j);
					int w = dfs_3(i,j);//返回(i,j)连通块1的个数.
					if(w==4*(a-1)||w==4*(b-1)) ans++;
				}
		printf("%d\n",ans);
	}
	return 0;
}
```

---

### 题解 2：CF11C How Many Squares?

- 作者：_NoOne（UID 48611）
- 发布时间：2020-02-13 11:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rm5sitk6

求出图中边长 >= 2的正方形数目。

	正方形有以下两种：

```cpp
	0000000		0000000    
	0111100		0010000
	0100100		0101000    
	0100100		0010000   
	0111100		0000000
```
且正方形的边或顶点不能与其它正方形的边或顶点相临。（样例1中只有右下角1个正方形，边长为2）

求合法正方形：

- 遇到1则分别按两种正方形的边的方向遍历，记录4条边的大小。

- 若大小不同，则不是合法正方形；

- 若4条边大小相同，则求出联通的1的数目，并将联通块清0。

- 如果4 * （边长 - 1）!= num, 则一定不是合法正方；否则为合法正方形。

Code:
```cpp
#include<bits/stdc++.h>
constexpr int MAXN = 255;
using namespace std;
int testCase, n, m, cnt, tot, Cnt1, Cnt2, Cnt3, Cnt4;
int mp[MAXN][MAXN];
int dr[8] = {1, 1, 1, 0, 0, -1, -1, -1};
int dc[8] = {-1, 0, 1, -1, 1, -1, 0, 1};
inline void clear(int r, int c) { //dfs清除连通的1并计数
	mp[r][c] = 0, tot++;
	for (int i = 0; i < 8; i++) {
		int toR = r + dr[i], toC = c + dc[i];
		if(toR < 1 || toR > n || toC < 1 || toC > m) continue;
		if (mp[toR][toC]) clear(toR, toC);
	}
}
inline int check1(int r, int c) { //判断是否存在第一种正方形 存在则返回(边长-1) 否则返回0
	Cnt1 = Cnt2 = Cnt3 = Cnt4 = 0;//第一种正方形遍历 一个方向遇到0则向另一个方向遍历
	while (mp[r][c]) if(r + 1 > n || !mp[r + 1][c]) break; else r++, Cnt1++; //向下
	while (mp[r][c]) if(c + 1 > m || !mp[r][c + 1]) break; else c++, Cnt2++; //向右
	while (mp[r][c]) if(r - 1 < 1 || !mp[r - 1][c]) break; else r--, Cnt3++; //向上
	while (mp[r][c]) if(c - 1 < 1 || !mp[r][c - 1]) break; else c--, Cnt4++; //向左
	if(Cnt1 == Cnt2 && Cnt2 == Cnt3 && Cnt3 == Cnt4) return Cnt1;
	return false; 
}
inline int check2(int r, int c) { //判断是否存在第二种正方形 存在则返回(边长-1) 否则返回0
	Cnt1 = Cnt2 = Cnt3 = Cnt4 = 0;
	while (mp[r][c]) //第二种正方形遍历
		if(r + 1 > n || c - 1 < 1 || !mp[r + 1][c - 1]) break; else r++, c--, Cnt1++;
	while (mp[r][c]) 
		if(r + 1 > n || c + 1 > m || !mp[r + 1][c + 1]) break; else r++, c++, Cnt2++;
	while (mp[r][c]) 
		if(r - 1 < 1 || c + 1 > m || !mp[r - 1][c + 1]) break; else r--, c++, Cnt3++;
	while (mp[r][c]) 
		if(r - 1 < 1 || c - 1 < 1 || !mp[r - 1][c - 1]) break; else r--, c--, Cnt4++;
	if(Cnt1 == Cnt2 && Cnt2 == Cnt3 && Cnt3 == Cnt4) return Cnt1;
	return false;
}
int main() {
	cin >> testCase;
	while (testCase--) {
		cin >> n >> m;
		cnt = 0;
		for (int i = 1; i <= n; i++) {
			getchar();
			for (int j = 1; j <= m; j++) mp[i][j] = getchar() - '0';
		}
		for (int i = 1; i <= n; i++) { 
			for (int j = 1; j <= m; j++) {
				if (mp[i][j]) {
					tot = 0;
					int num1 = check1(i, j), num2 = check2(i, j); 
					clear(i, j); //清0 并统计联通的1的数目
					if(num1 * 4 == tot || num2 * 4 == tot) cnt++;
					//(边长-1) * 4 = 联通的1的数目, 找到合法正方形
				} 
			}
		}
		cout << cnt << endl;
	}
	return 0;
}
```

---

### 题解 3：题解 CF11C 【How Many Squares?】

- 作者：叶枫（UID 126772）
- 发布时间：2019-09-04 16:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tt19sxh4

### 题意

你有一个$01$矩阵。里面有多少个正方形？其中正方形的边用$1$表示:其中有两种正方形

- 这种的 

```
0000000
0111100 
0100100
0100100 
0111100
0000000 有1个正方形
```
- 这种的

```
0000000
0010000
0101000
0010000
0000000 有一个正方形
```
所以搜索即可

### $Code$
```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#include<cmath>
#include<cstdlib>
#include<algorithm>
#include<string>
#define ll long long
#define maxn 10050
#define inf 2147483647
#define mod 10003
#define eps 1e-6
#define pi acos(-1.0)
#define de(x) ((x)*(x))
using namespace std; 
inline int read(){
    int x=0,f=1; char ch=getchar();
    while(!isdigit(ch)) {if(ch=='-')f=-1;ch=getchar();}
    while(isdigit(ch)) {x=x*10+ch-48;ch=getchar();}
    return x*f;
} 
const int dx[9]={0,1,1,1,0,0,-1,-1,-1};
const int dy[9]={0,1,0,-1,1,-1,1,0,-1};
int n,m,t;
char s[550][550];
inline int dfs(int x,int y,int &t){//不用我说
	if(s[x][y]!='1') return 0;
	s[x][y]='2'; t++;
	for(int i=1;i<=8;i++)
	if(x+dx[i]>=0&&y+dy[i]>=0&&x+dx[i]<n&&y+dy[i]<m)
		dfs(x+dx[i],y+dy[i],t);
	return 0;
}
inline int check1(int x,int y,int cnt){//看着看着就懂了，下同
	if(x+cnt>=n||y+cnt>=m) return 0;
	for(int i=1;i<=cnt;i++){
		if(s[x][y+i]!='2') return 0;
		if(s[x+cnt][y+i]!='2') return 0;
		if(s[x+i][y]!='2') return 0;
		if(s[x+i][y+cnt]!='2') return 0; 
	}
	return 1;
}
inline int check2(int x,int y,int cnt){/
	if(y+cnt>=m||x+cnt*2>=n||y-cnt<0||s[x+cnt*2][y]!='2') return 0;
	for(int i=1;i<=cnt;i++){
		if(s[x+i][y+i]!='2') return 0;
		if(s[x+i][y-i]!='2') return 0;
		if(s[x+2*cnt-i][y-i]!='2') return 0;
		if(s[x+2*cnt-i][y+i]!='2') return 0;
	}
	return 1;
}
signed main(){
	int T=read();
	while(T--){
		n=read(); m=read();
		int ans=0;
		for(int i=0;i<n;i++) cin>>s[i];
		for(int i=0;i<n;i++)
		for(int j=0;j<m;j++)
		if(s[i][j]=='1'){
			t=0; dfs(i,j,t);
			if(t%4==0&&t<=4*min(m,n)){
				ans+=check1(i,j,t/4);
				ans+=check2(i,j,t/4); 
			}
		}
		printf("%d\n",ans);
	}
    return 0;
}

```

---

