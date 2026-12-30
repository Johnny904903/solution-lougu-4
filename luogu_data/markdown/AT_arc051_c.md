# AT_arc051_c [ARC051C] 掛け算

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc051_c

## 题目描述

给定 $N$ 个整数 $a_1,\ a_2,\ \ldots,\ a_N$，你需要进行如下操作 $B$ 次：每次将当前最小的数乘以 $A$。

操作结束后，请将得到的所有整数按升序排列，并依次输出。

输出时，请输出每个数对 $10^9+7$ 取余的结果。

注意，排序时应按实际数值排序，而不是按取余后的结果排序。

## 输入格式

输入以如下格式从标准输入中给出：

> $N$ $A$ $B$ $a_1$ $a_2$ ... $a_N$

## 输出格式

输出 $N$ 行。

第 $i$ 行输出排序后第 $i$ 个整数对 $10^9+7$ 取余的结果。

## 样例

### 样例输入 #1

```text
3 10 3
1 99 10
```

### 样例输出 #1

```text
99
100
100
```

### 样例输入 #2

```text
2 100001 2
1 200000
```

### 样例输出 #2

```text
200000
199931
```

### 样例输入 #3

```text
10 123 1000000000
394632992 714094234 84420 5 3439891 3395 35 58 5001 730
```

### 样例输出 #3

```text
954804718
385989482
948741792
268211139
100694402
492858064
955116743
68100851
154525400
479209143
```

## 提示

### 限制条件

- $1 \leq N \leq 50$
- $1 \leq a_i \leq 1,000,000,000$
- $1 \leq A, B \leq 1,000,000,000$
- $A$ 是整数

### 样例解释 2

操作结束后，得到的两个整数为 $20000,\ 10000200001$。请注意输出时要对 $10^9+7$ 取余。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：[ARC051C] 掛け算 题解

- 作者：wwwwwza（UID 559526）
- 发布时间：2023-11-13 20:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ruoa2h41

## [题目传送门](https://www.luogu.com.cn/problem/AT_arc051_c)

## 题解
> 对于这道题首先要分类讨论，判断 $A$ 是否等于 $1$。

### 当 $A=1$ 时
直接将输入的数组排序后输出即可。

### 当 $A \neq 1$ 时

1. 按照题目模拟至 $\min\limits_{i=1}^{n} a_i \times A > \max\limits_{i=1}^{n} a_i$，因为 $10^9<2^{30}$，即每个数最多被乘上 $30$ 次，所以可以直接模拟。

2. 接下来就是周期性的模拟了，因为 $\min\limits_{i=1}^{n} a_i \times A > \max\limits_{i=1}^{n} a_i$，所以按照题目模拟一定是先将 $a_1$ 乘上 $A$，再将 $a_2$ 乘上 $A$，以此类推。

3. 将 $B$ 减去最开始模拟所用的步数，最后的结果为 $a_i=a_i \times A^{B/n+(i \leq b \bmod n)}$。

4. 乘多一次 $A$ 的数一定比乘少一次 $A$ 的数小，所以要将乘后的数组分成两段，$[1,b \bmod n]$ 和 $[(b \bmod n) +1,n]$，分别输出。

## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7;
int n,a,b,p[55],cnt=0;
int ksm(int a,int b){//快速幂 
	int sum=1;
	while(b){
		if(b&1)sum=sum*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return sum;
}
signed main(){
	cin >>n>>a>>b;
	for(int i=1;i<=n;i++)cin >>p[i];
	sort(p+1,p+1+n);
	if(a==1){//分类讨论 
		for(int i=1;i<=n;i++)cout <<p[i]<<endl;
		return 0;
	}
	while(b&&p[1]*a<=p[n]){//按题意模拟至可循环计算的状态 
		p[1]*=a;b--;
		sort(p+1,p+1+n);
	} 
	int c=b/n,d=b%n;
	//计算答案 
	for(int i=1;i<=n;i++)p[i]=p[i]*ksm(a,c+(i<=d))%mod;
	//输出答案 
	for(int i=d+1;i<=n;i++)cout <<p[i]<<endl;
	for(int i=1;i<=d;i++)cout <<p[i]<<endl;
	return 0;
}

```

---

### 题解 2：掛け算 题解

- 作者：e4fsrc2e4fsrc2（UID 749743）
- 发布时间：2023-12-15 21:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c8uc9i9v

## [掛け算](https://www.luogu.com.cn/problem/AT_arc051_c)
## 思路分析
介于已经有一篇题解了，我就再补充一种更好想的做法。~~（但是难调）~~

首先，我们记录下每一个数的初始值和乘 $A$ 的次数，然后用一个小根堆来维护这一个序列，最后用快速幂求出每一个数模 $10^9+7$ 的值即可。

对于小根堆里的数来说，想比较出两个数的大小，就先除以这两个数的最大的可写成 $A^k$ 形式的数，然后累成起来，最后比较大小。

就像这样：
```cpp
//小根堆所用的结构体
struct node{
    ll x;int id,cnt;
    bool operator<(const node&t)const{
        if(t.cnt>cnt){
            ll cntt=t.cnt-cnt,xx=t.x;
            while(xx<x&&cntt)xx*=a,cntt--;
            return!cntt&&xx<x;
        }
        ll cntt=cnt-t.cnt,xx=x;
        while(xx<t.x&&cntt)xx*=a,cntt--;
        return cntt||xx>t.x;
    }
};
```
很显然有一种 $O(b\log n)$ 的做法：
```cpp
while(b--)q.push({q.top().x,q.top().cnt+1}),q.pop();
```
然后我们考虑优化：
- 对于这个序列，如果 $B$ 足够大，那么必然会出现规律：当每个数都当过最小的数后便会出现重复

所以只要求出这段规律的大小即可。

考虑用一个 `vis` 数组维护每个数是否出现过，`cnt` 记录已经出现了多少个不同的数：
```cpp
while(b>0){
        if(cnt==n)break;
        node f=q.top();q.pop();
        if(!vis[f.id])vis[f.id]=1,cntt++;
        _cnt++,cnt[f.id]++,b--;
        q.push({f.x,f.id,f.cnt+1});
    }
```
最后计算出每个数乘 $A$ 的次数即可。

Tip：
1. 要开 `long long`
2. 需要特判 $1$ 的情况
## [AC 代码](https://atcoder.jp/contests/arc051/submissions/48511739)

---

