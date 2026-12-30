# AT_ddcc2020_qual_d Digit Sum Replace

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ddcc2020_qual_d

## 题目描述

DDCC 20XX 的预选赛预计有 $N$ 名程序员参加。然而，由于会场限制，正式赛最多只能有 $9$ 人参加。

因此，预选赛将分为若干轮，以淘汰赛的方式进行，规则如下：

- 第一轮所有 $N$ 人都参加。
- 当某一轮有 $X\ (X \geq 10)$ 人参加时，下一轮晋级人数的决定方式如下：
  - 在 $X$ 的十进制表示中，任选一组连续的 $2$ 位数字，将这两位数字用它们的和替换，得到的新数即为晋级人数。
    例如，$X=2378$ 时，可以选择 $2,3$，晋级人数为 $578$；选择 $3,7$，晋级人数为 $2108$；选择 $7,8$，晋级人数为 $2315$。
    $X=100$ 时，无论选择哪一组 $2$ 位，晋级人数都为 $10$。
- 当晋级人数不超过 $9$ 人时，预选赛结束。

DDCC 20XX 的负责人“りんご”希望举办尽可能多轮的预选赛。
请你求出最多可以举办多少轮预选赛。

注意，参赛人数 $N$ 可能非常大，因此以两个整数序列 $d_1,\ldots,d_M$，$c_1,\ldots,c_M$ 的形式给出。
这表示 $N$ 是一个十进制下有 $c_1 + c_2 + \ldots + c_M$ 位的数，前 $c_1$ 位都是 $d_1$，接下来的 $c_2$ 位都是 $d_2$，以此类推，最后 $c_M$ 位都是 $d_M$。

## 输入格式

输入以如下格式从标准输入读入：

> $M\ d_1\ c_1\ d_2\ c_2\ \ldots\ d_M\ c_M$

## 输出格式

输出最多可以举办的预选赛轮数。

## 样例

### 样例输入 #1

```text
2
2 2
9 1
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3
1 1
0 8
7 1
```

### 样例输出 #2

```text
9
```

## 提示

### 数据范围

- $1 \leq M \leq 200000$
- $0 \leq d_i \leq 9$
- $d_1 \neq 0$
- $d_i \neq d_{i+1}$
- $c_i \geq 1$
- $2 \leq c_1 + \ldots + c_M \leq 10^{15}$

### 样例解释 1

在本例中，第一轮有 $N=229$ 人参加。比赛可能的过程如下：
- 第 $1$ 轮 $229$ 人参加，第 $2$ 轮 $49$ 人参加，第 $3$ 轮 $13$ 人参加，最终 $4$ 人晋级正式赛。
此时，预选赛共举办了 $3$ 轮，这也是最优解。

### 样例解释 2

在本例中，第一轮有 $1000000007$ 人参加。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_ddcc2020_qual_d

- 作者：princessyyx（UID 530186）
- 发布时间：2023-07-13 10:52
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kymjd1qr

## 一道很水的思维题
遇到奆的单个数据 $N \leq 10^{15}$，考虑推理结论。

## 结论推理
不难发现，虽然 $N$ 整体很难操作，我们可以从题目给定的对 $N$ 的拆分下手。

显然的，每次操作进位会让 $N$ 的数字和减 9 或不进位让 $N$ 的位数减 1。

要使得其数字和变为个位数，次数是能算出来的 $(\sum\limits_{i=1}^m c_i \times d_i-1)\div9-1$。

同理，让 $N$ 变为个位数的操作次数也能算的 $\sum\limits_{i=1}^m c_i-1$。

他们的和即为所求。不说了，看代码。

## AC 代码
```cpp
#include <iostream>
using namespace std;
long long m,c,d,x,y;
int main(){cin>>m;while(m--)cin>>d>>c,x+=c*d,y+=c;cout<<y+((x-1)/9)-1;}
//结论在此，代码不长，请勿抄袭
```

---

### 题解 2：题解：AT_ddcc2020_qual_d Digit Sum Replace

- 作者：Wangchenxi2013（UID 1401495）
- 发布时间：2025-09-29 18:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z8wi8pe5

[题目传送门](https://www.luogu.com.cn/problem/AT_ddcc2020_qual_d)
## 思路
注意到这一题的数据范围比较大，所以应该是一道思维题。因为每一次操作都会减少一位，或者数字和减去九，于是可以先算出数字和与位数，设数字和为 $sum$，有 $x$ 位，答案就是 $\frac {sum-1}{9}+x-1$。
## 代码
```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,sum,x;
signed main(){
  cin>>n;
  for(int i=1;i<=n;i++){
    int c,d;
    cin>>d>>c;
    sum+=c*d;
    x+=c;
  }
  cout<<(sum-1)/9+x-1;
}
```

---

### 题解 3：AT_ddcc2020_qual_d Digit Sum Replace 题解

- 作者：52luogu（UID 766476）
- 发布时间：2023-07-14 10:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t1ysizyp

## 题目描述
### 分析
将一个数 $N$ 的相邻位不断合并，求出可以合并的次数。
### 提示
题目中超大的取值范围已经告诉了我们这是一道有规律的思维题。
## 顺推思路
我们可以从 $N$ 的拆分入手，不难发现规律就是每当 $N$ 一次合并要么让 $N$ 的位数减 1（不进位），要么让 $N$ 的数字和减 9（即进位）。
## 解法
只需要记录位数，以及数字和即可，具体解法见代码注释。
## 代码和注释
```cpp
#include<bits/stdc++.h>
using namespace std;
const int mn=1e6+5;
long long sum,wei,ans; 
int main(){
	ios::sync_with_stdio(0);//让代码更快 
	cin.tie(0);
	int n;
	cin>>n;
	for(int i=1;i<=n;i++){
		long long x,y;//di和ci 
		cin>>x>>y;
		wei+=y;//记录位数 
		sum+=x*y;//记录数字和 
	}
	cout<<wei-1+((sum-1)/9);//因为要留最后的个位所以将位数-1...sum-1是因为放止n为9的倍数导致最后剩下0 
	return 0;
}
//蒟蒻的第一篇题解
```

---

### 题解 4：AT_ddcc2020_qual_d

- 作者：orpg（UID 964306）
- 发布时间：2023-07-13 19:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u0b9qwth

## [题目传送门](https://www.luogu.com.cn/problem/AT_ddcc2020_qual_d)
### 题目描述
给你一个数，每一次操作，可以将相邻的两位合并。

举个栗子：945，如果我们选择合并 4 和 5，那么就会变成 99，如果选择 9 和 4 合并那么就会变成 135。

题目问我们一共可以做多少次操作，使得这个数可以变成一位数。
### 题目分析
不难发现，如果进位了，即 945 变成 135。数字和就从 18 变成 9。

如果没进位，那数就会缩小一位。

记数字和为 $tot$，数字位数为 $num$。则最多的操作次数就是 $(sum-1)/9+(num-1)$。
### 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
ll m,d,c;
ll tot,num;
main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>m;
	for(int i=1;i<=m;i++){
		cin>>d>>c;
		num+=c;
		tot+=c*d;
	}
	cout<<((tot-1)/9)+num-1<<'\n';
	return 0;
}
```

---

### 题解 5：Atcoder DDCC2020Qual_D题解

- 作者：StеlІаwіnD（UID 222865）
- 发布时间：2022-04-01 19:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3vbor4kf

[题面](https://atcoder.jp/contests/ddcc2020-qual/tasks/ddcc2020_qual_d)

[没说更佳的阅读体验](https://www.cnblogs.com/1358id/p/16088602.html)

题意：
给你一个数，他的前 $d_1$ 位都是 $c_1$ ，接下来 $d_2$ 位是 $c_2$ ，以此类推。每一次操作，你可以选两个相邻的数码，将它们相加以后放回去。问多少次操作以后这个数会变成 $1$ 。 $\Sigma d_i\leq10^{15}$ 。

-----
举个例子。 $2378$ 可以变成 $2108$ 或 $578$ 。可以发现，第一种变化方法，他的数字总和恰好减小了 $9$ ，而第二种方法，他的数位个数减小了 $1$ 。

我们的目标是让他数字总和小于 $9$ 且只剩一位数，那么我们操作的次数可以计算出是唯一的。

算出数字和减到一位数的操作次数是 $(sum-1)\div 9$ ，数字位数剩最后一位的操作次数为 $num-1$ ，两者相加就是你要的答案。

```cpp
int m, num, sum, d, c;

signed main() {
 
  read(m);
  rep(i, 0, m) {
    read(c), read(d);
    num += d;
    sum += d * c;
  }
  print(num + ((sum - 1) / 9) - 1);

  return 0;
}
```

---

### 题解 6：Digit Sum Replace 题解

- 作者：WOL_GO（UID 999081）
- 发布时间：2023-07-13 20:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pyk7z4lp

# [题目传送门](https://www.luogu.com.cn/problem/AT_ddcc2020_qual_d)

一道裸的数学题。

题目的意思是，每当你进行了一次操作，相邻的数位就会合并，所以只要合并后没有进位，那么这个数的数位就会少一位，否则数字和 $-9$。把数字和设为 $sum$，数字位数设为 $num$，那么，答案就为 $num+\frac{sum-1}{9}-1$，输出方可。

## 代码

```cpp
#include<bits/stdc++.h>
//#define ll long long
//#define pir pair<int,int>
//#define ff first
//#define ss second
#define int long long
using namespace std;
void read(int &xx){
	register char ch=getchar();
	register int ans=0;
	char t=0;
	while(!isdigit(ch))t|=ch=='-',ch=getchar/*_unlocked*/();
	while(isdigit(ch))ans=(ans<<3)+(ans<<1)+(ch^48),ch=getchar/*_unlocked*/();
	xx=t?-ans:ans;
	return ;
}
void write(int x){
	if(x<0){
		putchar('-');
		x*=-1;
	}
	char wr[18];
	int cnt=1;
	if(x==0){
		putchar('0');
		putchar('\n');
		return ;
	}
	while(x){
		wr[cnt++]=x%10+'0';
		x/=10;
	}
	for(cnt--;cnt;cnt--){
		putchar(wr[cnt]);
	}
	putchar('\n');
	return;
}
const int maxn=1e6+5;
int n,a[maxn],sum,num;
main(){
	read(n);
	for(int i=1;i<=n;i++){
		int x,y;
		read(x);
		read(y);
		sum+=x*y;
		num+=y;
	}
	write(num+(sum-1)/9-1);
	return 0;
}
```

---

