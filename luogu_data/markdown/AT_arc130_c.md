# AT_arc130_c [ARC130C] Digit Sum Minimization

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 枚举, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc130_c

## 题目描述

给定正整数 $a$ 和 $b$，其中 $a$ 和 $b$ 的每一位数字都不为 $0$。

请重新排列 $a$ 和 $b$ 的各位数字，使得 $a+b$ 的各位数字之和最小。

## 输入格式

输入从标准输入中以如下格式给出。

> $a$ $b$

## 输出格式

请输出重新排列后的 $a$ 和 $b$，使得 $a+b$ 的各位数字之和最小。第一行输出 $a$，第二行输出 $b$。

如果有多组答案，输出任意一组均可。

## 样例

### 样例输入 #1

```text
253
286
```

### 样例输出 #1

```text
532
268
```

### 样例输入 #2

```text
345
556
```

### 样例输出 #2

```text
435
565
```

### 样例输入 #3

```text
123
987987
```

### 样例输出 #3

```text
312
799788
```

### 样例输入 #4

```text
11111111111111111111
111111111111111111111111111111
```

### 样例输出 #4

```text
11111111111111111111
111111111111111111111111111111
```

## 提示

## 限制条件

- $1\leq a,\ b < 10^{100000}$
- $a$ 和 $b$ 的每一位数字都不为 $0$

## 样例解释 1

$532+268=800$，其各位数字之和为 $8+0+0=8$。另外，输出 $(a,b)=(325,682)$ 也是正确答案。

## 样例解释 2

$435+565=1000$，其各位数字之和为 $1+0+0+0=1$。

## 样例解释 3

$312+799788=800100$，其各位数字之和为 $8+0+0+1+0+0=9$。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_arc130_c [ARC130C] Digit Sum Minimization

- 作者：greater_than（UID 709636）
- 发布时间：2026-05-02 12:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ey667sle

::::info[Solution]
首先一个自然的想法就是把两个字符串从小到大排序，但这明显是不对的。比如说样例的 `345` 和 `556`，为什么不优？因为我们把数字浪费在后面了，让个位上的数字大了。

于是正解显然：先确定最后一位，让其不小于 $10$，然后后面的为就要和不小于 $9$，且尽量小，这个是容易的，具体见代码。

时间复杂度 $O(n)$，常数巨大为 $9^2$。
::::
::::info[Code]
```cpp
#include<bits/stdc++.h>
#define fo(i,a,b) for(int i(a);i<=(b);++i)
#define dfo(i,a,b) for(int i(a);i>=(b);--i)
#define int long long
using namespace std;
string s,t;
int cs[15],ts[15],tt[15],ct[15];
struct node{
	int ans;
	string a1,a2;
	bool operator < (const node &a) const {
		return ans<a.ans;
	}
};
inline node calc(int a,int b){
	fo(i,1,9)ts[i]=cs[i],tt[i]=ct[i];
	string S(1,a+'0'),T(1,b+'0');int res=1;
	fo(i,1,9)
		fo(j,1,9)
			if(i+j>=9){
				int kk=min(ts[i],tt[j]);
				res+=kk;
				char ii=i+'0',jj=j+'0';
				fo(k,1,kk)S+=ii;
				fo(k,1,kk)T+=jj;
				ts[i]-=kk;
				tt[j]-=kk;
			}
	res+=max(ts[9],tt[9]);
	dfo(i,9,1){
		char ii=i+'0';
		fo(j,1,ts[i])S+=ii;
		fo(j,1,tt[i])T+=ii;
	}
	reverse(S.begin(),S.end());
	reverse(T.begin(),T.end());
	return {res,S,T};
} 
inline void solve(){
	cin>>s>>t;
	node ans={0,s,t};
	for(char c:s)++cs[c-'0'];
	for(char c:t)++ct[c-'0'];
	fo(i,1,9)
		fo(j,1,9)
			if(cs[i]&&ct[j]&&i+j>=10){
				cs[i]--,ct[j]--;
				ans=max(ans,calc(i,j));
//				cout<<i<<" "<<j<<" "<<ans.ans<<" "<<ans.a1<<" "<<ans.a2<<'\n';
				cs[i]++,ct[j]++;
			}
	cout<<ans.a1<<'\n'<<ans.a2;
}
signed main(){
	ios::sync_with_stdio(false),cin.tie(nullptr);
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 2：ARC130C 题解

- 作者：XYQ_102（UID 712337）
- 发布时间：2024-04-03 12:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jk3ocfad

首先我们自然的想法就是拼出最多的进位，这显然是正确的，我们想拼出尽量多的 $10$，然后接尽量多的 $9$。

仔细观察，其实我们只用拼出一个 $10$，后面都拼 $9$ 就可以，也就是 $s_0+t_0\geq10,i>1,s_i+t_i\geq9$。

由于只有 $s_0$ 和 $t_0$ 是特殊的，于是考虑枚举这两个数就做完了。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define inf 1e9
const int maxn=2e5+10;
const int mod=1e9+7;
inline int read(){
	int x=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9'){x=(x<<1)+(x<<3)+c-'0';c=getchar();}
	return x*f;
}
#define str string
str s,t;
int n,m,cs[10],ct[10],ts[10],tt[10];
#define pip pair<int,pair<str,str>>
#define mkp make_pair
#define fi first
#define se second
inline pip calc(int a,int b){
	for(int i=1;i<=9;i++)ts[i]=cs[i],tt[i]=ct[i];
	string S(1,a+'0'),T(1,b+'0');int res=1;
	for(int i=1;i<=9;i++)
		for(int j=1;j<=9;j++)if(i+j>=9){
			int c=min(ts[i],tt[j]);
			ts[i]-=c;tt[j]-=c;res+=c;
			S+=str(c,i+'0'),T+=str(c,j+'0');
		}
	res+=max(ts[9],tt[9]);
	for(int i=9;i>=1;i--)
		S+=str(ts[i],i+'0'),T+=str(tt[i],i+'0');
	reverse(S.begin(),S.end());
	reverse(T.begin(),T.end());
	return mkp(res,mkp(S,T));
} 
int main(){
	cin>>s>>t;
	pip ans=mkp(0,mkp(s,t));
	for(char c:s)cs[c-'0']++;
	for(char c:t)ct[c-'0']++;
	for(int i=1;i<=9;i++)
		for(int j=1;j<=9;j++)
			if(cs[i]&&ct[j]&&i+j>=10){
				cs[i]--,ct[j]--;
				ans=max(ans,calc(i,j));
				cs[i]++,ct[j]++;
			}
	cout<<ans.se.fi<<endl<<ans.se.se;
	return 0;
}
```

---

### 题解 3：ARC130C 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-20 11:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/48xnmn84

分类讨论，但是写起来挺答辩的。

首先发现我们要使进位尽量多。

特判怎么重排都没有进位的情况（$a_i + b_i < 10$）。然后枚举个位选的两个数字，并且要求它们和 $\ge 10$。

- 如果当前位两个位都有数字，那么从小到大枚举数位的和 $\in [9, 18]$；如果有数字加起来等于枚举的和就直接进入下一位。注意要优先选非 $9$ 的数，这样留给后面只有一位有数字的进位就更多。如果当前位不可能产生进位了，那么就直接摆烂，随便选。
- 如果当前位只有一位有数字，优先选 $9$，然后再选其他的（其实不需要）。

然后就做完了。

[code](https://atcoder.jp/contests/arc130/submissions/41525192)

---

