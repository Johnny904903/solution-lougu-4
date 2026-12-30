# CF42C Safe cracking

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF42C

## 题目描述

现在，你们要解决一个非常非常简单的问题--破解保险箱。四个正整数一个接一个地站在保护保险箱的圆圈上。你知道，要打开这个引人注目的保险箱，必须使所有四个数字都等于 $1$。操作如下：你可以选择两个相邻的数字，然后都增加 $1$；你可以选择两个相邻的偶数，然后都除以 $2$。除此之外，别无其他。打开保险箱。

## 输入格式

一行，四个用空格分开的正整数，分别代表四个在圆上的数字，这四个数都不大于 $10^9$。

## 输出格式

如果有多于一个解法，输出其中任意一个即可。

## 样例

### 样例输入 #1

```text
1 2 4 2
```

### 样例输出 #1

```text
/2
/3
```

### 样例输入 #2

```text
3 3 1 1
```

### 样例输出 #2

```text
+1
/1
/1
```

### 样例输入 #3

```text
2 1 2 4
```

### 样例输出 #3

```text
/3
/4
```

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解

- 作者：__Cby___（UID 734049）
- 发布时间：2023-10-03 14:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tfd07eyv

## 警钟 
- 1.这道题不同于别的 `CF` 题，有多组数据，像楼下写的那样，只有一组数据，事实上有几十个测试点，一个测试点就 $4$ 个数不会再多!!  
- 2.此题中，那个无解 $-1$ 是没用的，~~不能不可以总司令了QWQ~~
- 3.需要有**肝帝**精神。

## 思路
### 思路
贪心求解，由于最大的要最先消除，所以每次找到最大的。  
若最大的为偶数:
- 1.若左边也为偶数，左边和最大的一起除以 $2$。  
- 2.若右边也为偶数，右边和最大的一起除以 $2$。  
- 3.若左右皆为奇数，左和最大加 $1$，最大和右加 $1$，最大和左除以 $2$。  

若最大的为奇数:
- 1.若左边也为奇数，左边和最大的一起加 $1$ 并除以 $2$。  
- 2.若右边也为奇数，右边和最大的一起加 $1$ 并除以 $2$。  
- 3.若左右皆为偶数，最大和右加 $1$，最大和左除以 $2$。 　
### 存储方式
用数组存，方便计算左右边。  
边计算边输出。  
## AC代码
```cpp
#include <iostream>
using namespace std;
int a[5];
int main(){
	for(int i=1;i<=4;i++){
		cin>>a[i];
	}
	while(1){
		int t=0;
		bool y=1;
		for(int i=1;i<=4;i++){
			if(t<a[i])t=i;//最大
			if(a[i]!=1)y=0;
		}
		if(y){//退出
			break;
		}
		int l=(t+3)%4,r=(t+1)%4;//找出左右的下标
		if(l==0)l=4;
		if(r==0)r=4;
		if(a[t]%2==0){
			if(a[l]%2==0){
				cout<<"/"<<l<<endl;
				a[l]/=2;a[t]/=2;
			}
			else if(a[r]%2==0){
				cout<<"/"<<t<<endl;
				a[t]/=2;a[r]/=2;
			}
			else if(a[l]%2==1&&a[r]%2==1){
				cout<<"+"<<l<<endl<<"+"<<t<<endl;
				a[l]++;a[r]++;a[t]+=2;
				cout<<"/"<<l<<endl;
				a[l]/=2;a[t]/=2;
			}
			else{
				cout<<-1<<endl;//没用
				break;
			}
		}
		else{
			if(a[l]%2==1){
				cout<<"+"<<l<<endl<<"/"<<l<<endl;
				a[l]++;a[t]++;a[l]/=2;a[t]/=2;
			}
			else if(a[r]%2==1){
				cout<<"+"<<t<<endl<<"/"<<t<<endl;
				a[t]++;a[r]++;a[t]/=2;a[r]/=2;
			}
			else if(a[l]%2==0&&a[r]%2==0){
				cout<<"+"<<t<<endl<<"/"<<l<<endl;
				a[t]++;a[r]++;a[t]/=2;a[l]/=2;
			}
			else{
				cout<<-1<<endl;//没用
				break;
			}
		}
	}
	return 0;
} 
```

---

### 题解 2：题解：CF42C Safe cracking

- 作者：KID2695（UID 544696）
- 发布时间：2025-10-27 09:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hcj1i5vn

省流：大力分讨。

考虑每“回合”的操作目标是减小最大的数字。

一个“回合”里我们需要干什么？

找到最大的那个数和具体位置，然后开始分讨：

- 最大值是偶数：

  - 左右相邻的位置有一个是偶数：
 
    - 直接让它们两个除以二。
   
  - 都是奇数：
 
    - 考虑让做两次加操作，让两侧变为偶数，最大值也是偶数，然后找到一边除以二。

- 最大值是奇数：

  - 左右相邻的位置有一个是奇数：
 
    - 直接让它们两个先加一，再除以二。
   
  - 都是偶数：
 
    - 考虑给一侧做加操纵，让中间和另一侧是偶数，然后除以二。

现在我们思考一下这样的构造是否可以在有限步数内解决任务。答案是一定的，因为最坏的情况是我们让某一个数上升一之后最大值除以了二，从整体上来看最大值一定是下降的。

```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#include<string>
#include<algorithm>
#include<cmath>
#define ll long long
//#define int long long
#define FOR(i,a,b) for(int i=(a);i<=(b);++i)
#define RFOR(i,a,b) for(int i=(a);i>=(b);--i)
#define rop(i,a,b) for(int i=(a);i<(b);++i)
#define rep(i,a,b) for(int i=(a);i>(b);--i)
using namespace std;
int iread(){int x=0,y=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') y=-1;c=getchar();}while('0'<=c&&c<='9'){x=(x<<3)+(x<<1)+(c^'0');c=getchar();}return x*y;}
ll lread(){ll x=0,y=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') y=-1;c=getchar();}while('0'<=c&&c<='9'){x=(x<<3)+(x<<1)+(c^'0');c=getchar();}return x*y;}
int l[5],r[5];
void init(){
	l[1]=4;r[1]=2;
	l[2]=1;r[2]=3;
	l[3]=2;r[3]=4;
	l[4]=3;r[4]=1;
}
int a[5];
signed main(){int T=1;while(T--){
	init();
	FOR(i,1,4) a[i]=iread();
	while(1){
		if(a[1]==a[2]&&a[2]==a[3]&&a[3]==a[4]&&a[4]==1) break;
		int bj=1;
		FOR(i,2,4){
			if(a[i]>a[bj]) bj=i;
		}
		if(a[bj]&1){
			if(a[l[bj]]&1){
				printf("+%d\n/%d\n",l[bj],l[bj]);
				a[l[bj]]++;
				a[bj]++;
				a[l[bj]]>>=1;
				a[bj]>>=1;
			}
			else if(a[r[bj]]&1){
				printf("+%d\n/%d\n",bj,bj);
				a[r[bj]]++;
				a[bj]++;
				a[bj]>>=1;
				a[r[bj]]>>=1;
			}
			else {//两侧全是偶数 
				printf("+%d\n/%d\n",bj,l[bj]);
				a[bj]++;
				a[r[bj]]++;
				a[bj]>>=1;
				a[l[bj]]>>=1;
			}
		}
		else {
			if(a[l[bj]]%2==0){
				printf("/%d\n",l[bj]);
				a[l[bj]]>>=1;
				a[bj]>>=1;
			}
			else if(a[r[bj]]%2==0){
				printf("/%d\n",bj);
				a[bj]>>=1;
				a[r[bj]]>>=1;
			}
			else {//两侧全是奇数 
				printf("+%d\n+%d\n/%d\n",l[bj],bj,bj);
				a[bj]+=2;
				a[l[bj]]++;
				a[r[bj]]++;
				a[bj]>>=1;
				a[r[bj]]>>=1;
			}
		}
	}
}return 0;}
```

---

### 题解 3：CF42C Safe cracking

- 作者：小杨小小杨（UID 315398）
- 发布时间：2021-09-21 19:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3bqwqsrt

## 题意
给你四个数，你可以选择两个相邻的数字都加一，或者选择两个相邻的数字都除以二，使得最终四个数都为一。
## 思路 
贪心算法加数学。   
因为最终结果要求你把每一个数都变成一，那么就可以这么去做：  

1. 找到这四个数中最大的。  

2. 判断它是奇数还是偶数和左右两个数是奇数还是偶数。  

3. 如果最大数是偶数：
	1. 如果它的左边那个数也是偶数，那么就把它自己和它左边的数分别除以二，并保存左边那个数（除）。
    
   2. 如果它的右边那个数也是偶数，那么就把它自己和它右边的数分别除以二，并保存它自己（除）。
   
   3. 如果它的左边那个数是奇数，且它的右边那个数也是奇数，那么就现将它和它左边的数分别加一，再将它和它右边的数分别加一，最后把它左边的数和它自己分别除以二，并保存它左边的数（加）、它自己（加）和它左边的数（除）。
4. 如果最大数是奇数：
	1. 如果它的左边那个数也是奇数，那么就把它自己和它左边的数分别加一再除以二，并两次保存左边那个数（加）。
    
   2. 如果它的右边那个数也是奇数，那么就把它自己和它右边的数分别加一除以二，并两次保存他自己（加）。
   
   3. 如果它的左边那个数是偶数，且它的右边那个数也是偶数，那么就将它和它右边的数分别加一，再把它左边的数和它自己分别除以二，并保存它自己（加）和他左边的数（除）。
   
 以上为核心思路。程序中我用 $1$ 表示除， $0$ 表示加。
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
int a[5],b[10001],c[10001],tot;
int main(){
	while (~scanf("%d%d%d%d",&a[1],&a[2],&a[3],&a[4])){
		tot=0;
		while (1){
			int ma=-1,top=0;
			for (int i=1;i<=4;i++)
				if (a[i]>ma) ma=a[i],top=i;
			if (ma==1) break;
			int l=(top-1+4-1)%4+1,r=top%4+1;
			if (a[top]%2==0){//上面都说了
				if (a[l]%2==0){
					a[top]/=2;a[l]/=2;
					b[++tot]=1;c[tot]=l;//保存
				}
				else if (a[r]%2==0){//上面都说了
					a[top]/=2;a[r]/=2;
					b[++tot]=1;c[tot]=top;//保存
				}
				else{//上面都说了
					a[top]=a[top]/2+1;a[l]=a[l]/2+1;a[r]++;
					b[++tot]=0;c[tot]=l;
					b[++tot]=0;c[tot]=top;
					b[++tot]=1;c[tot]=l;//保存
				}
			}
			else{
				if (a[l]%2){//上面都说了
					a[top]=a[top]/2+1;a[l]=a[l]/2+1;
					b[++tot]=0;c[tot]=l;
					b[++tot]=1;c[tot]=l;//保存
				}
				else if (a[r]%2){//上面都说了
					a[top]=a[top]/2+1;a[r]=a[r]/2+1;
					b[++tot]=0;c[tot]=top;
					b[++tot]=1;c[tot]=top;//保存
				}
				else{//上面都说了
					a[top]=a[top]/2+1;a[r]++;a[l]/=2;
					b[++tot]=0;c[tot]=top;
					b[++tot]=1;c[tot]=l;//保存
				}
			}
		}	
		for (int i=1;i<=tot;i++,putchar(10))
			if (b[i]) printf("/%d",c[i]);
			else printf("+%d",c[i]);
	}
	return 0;
}

```

---

